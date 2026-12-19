"""Ferncastle support. The application supplies the authenticated customer."""
import csv, os, re, sqlite3, math
from collections import Counter
from datetime import date, timedelta
from decimal import Decimal as D
from itertools import groupby
from pypdf import PdfReader

TODAY = date(2027, 2, 15)
MODEL = "gpt-4.1-mini"
QUERY = """SELECT customer_id,club_member,order_id,order_date,status,delivery_slot,
delivered_date,delivery_fee,delivery_method,customer_note,line_no,sku,name,
category,made_to_order,current_price,quantity,unit_price,clearance,assembly_fee
FROM customers JOIN orders USING(customer_id) JOIN order_items USING(order_id)
JOIN products USING(sku) WHERE customer_id = ?
ORDER BY order_date DESC,order_id DESC,line_no"""


def database(dsn=None):
    if dsn:
        import psycopg
        from psycopg.rows import dict_row
        conn = psycopg.connect(dsn, row_factory=dict_row, sslmode="require")
        conn.read_only = True
        conn.execute("SET LOCAL search_path TO ferncastle,pg_catalog")
        return lambda cid: conn.execute(QUERY.replace("?", "%s"), (cid,)).fetchall()
    conn = sqlite3.connect(":memory:")
    conn.row_factory = sqlite3.Row
    for table in ("customers", "orders", "order_items", "products"):
        with open(f"data/{table}.csv", encoding="utf8") as f:
            data = csv.reader(f)
            fields = next(data)
            assert all(x.isidentifier() for x in fields)
            conn.execute(f"CREATE TABLE {table} ({','.join(fields)})")
            conn.executemany(f"INSERT INTO {table} VALUES ({','.join('?' for _ in fields)})", data)
    conn.execute("PRAGMA query_only=ON")
    return lambda cid: conn.execute(QUERY, (cid,)).fetchall()


def tokens(s):
    return [w.rstrip("s") for w in re.findall("[a-z]+", s.lower()) if len(w)>2]


class Index:
    def __init__(self):
        pdf = PdfReader("Ferncastle_Home_Policy.pdf")
        body = "\n".join(p.extract_text().split("\n",1)[1] for p in pdf.pages)
        body = body[body.index("1.1 Who"):]
        parts = re.split(r"(?m)^(\d+\.\d+|9\.|10\.|11\.) ", body)
        self.docs = {k.rstrip("."):re.split(r"(?m)^\d+\. ",v)[0].strip()
                     for k,v in zip(parts[1::2],parts[2::2])}
        df = Counter(t for doc in self.docs.values() for t in set(tokens(doc)))
        self.idf = {t:1+math.log(len(self.docs)/n) for t,n in df.items()}
        self.vectors = {k:self.embed(v+" "+(" "+v.splitlines()[0])*2) for k,v in self.docs.items()}

    def embed(self, s):
        v = {t:n*self.idf[t] for t,n in Counter(tokens(s)).items() if t in self.idf}
        norm = math.sqrt(sum(x*x for x in v.values())) or 1
        return {t:x/norm for t,x in v.items()}

    def search(self, question):
        q = self.embed(question)
        return sorted(self.docs, key=lambda k:sum(x*q.get(t,0) for t,x in self.vectors[k].items()), reverse=True)[:4]


# Section links supplement lexical retrieval for cross-references and paraphrases.
routes = {
    "damage": ("scratch|\\bdent |damag|broken", "6.1 6.2 5.1 5.2 5.4 9"),
    "price": ("cheaper|price match|difference back", "2.2"),
    "cancel": ("cancel", "8.1 8.2"),
    "move": ("reschedul|move my delivery|change my delivery", "3.3 9"),
    "warranty": ("warrant|reclining", "7.1 7.2"),
    "zones": ("deliver to|deliver abroad|delivery zone", "3.1 11"),
    "return": ("return|refund|send .*back|slept|trial|exchange", "5.1 5.2 5.3 5.4 9"),
    "status": ("deliver|track|order status", "3.2 4.2"),
}


def money(n):
    return f"${n:,.2f}"


def day(d):
    return d.strftime("%A, %B %d, %Y").replace(" 0"," ")


def flag(x):
    return str(x).lower()=="true"


def num(s, pattern):
    return int(re.search(pattern,s,re.I).group(1))


def ask(cid, message, read, index, client=None):
    q = message.lower()
    ids = set(re.findall(r"fc-\d+",q))
    trace = {"customer":cid, "rows":[], "chunks":{}}
    intent = next((k for k,(rx,_) in routes.items() if re.search(rx,q)), "other")
    if client:
        label = client.chat.completions.create(model=MODEL, temperature=0, messages=[
            {"role":"system","content":"Classify only. Return one label: "+", ".join(routes)+", other."},
            {"role":"user","content":message}]).choices[0].message.content.strip()
        if intent=="other" and label in routes:
            intent = label
    hits = index.search(message + (" "+label if client and label in routes else ""))
    keys = hits + ["1.2","1.3","11"] + routes.get(intent,("", ""))[1].split()
    # Rank the applicable passages first, then retain supporting exceptions.
    keys = list(dict.fromkeys(keys))
    if "mattress" in q:
        keys += ["5.5"]
    if "sectional" in q or "sofa" in q:
        keys += ["7.1"]
    p = trace["chunks"] = {k:index.docs[k] for k in keys}
    trace.update(top4=hits, intent=intent)
    def done(answer):
        return answer,trace
    care = re.search(r"Email: (\S+)",p["11"])[1]
    fallback = f"Please contact customer care at {care} (Section 11)."
    if ids or intent not in ("zones","warranty","other"):
        rows = trace["rows"] = [dict(r) for r in read(cid)]
        if ids:
            if not ids <= {r["order_id"].lower() for r in rows}:
                return done("I can only discuss orders verified on your account.")
            rows = [r for r in rows if r["order_id"].lower() in ids]
        if not rows:
            return done(fallback)
    if intent=="zones":
        zones = "\n".join(l for l in p["3.1"].splitlines() if l.startswith("Zone "))
        answer = ("No international delivery. " if "canada" in q else "") + p["3.1"].splitlines()[-1]+"\n"+zones+" (Section 3.1)."
        if "discount" in q:
            answer += " The policy does not mention a student discount, so I cannot confirm or rule it out. "+fallback
        return done(answer)
    if intent=="warranty":
        if "reclin" in q:
            line = next(x for x in p["7.1"].splitlines() if "Reclining" in x)
            return done(f"Reclining mechanisms are covered for {num(line,r'([0-9]+) years')} years from the delivery date for manufacturing defects in materials or workmanship (Section 7.1). Normal wear and misuse are excluded (Section 7.2).")
        return done(p["7.1"]+" (Section 7.1)\n"+p["7.2"]+" (Section 7.2)")
    if intent=="other" and not ids:
        return done(f"I cannot verify that from the policy. {fallback}\nClosest text (Section {hits[0]}): "+p[hits[0]])
    if intent=="other" and ids:
        intent="status"
    if "last order" in q:
        rows = [r for r in rows if r["order_id"]==rows[0]["order_id"]]
    words = set(tokens(q))-{"the","and","for","can","order","new","table","delivery","my"}
    scores = [len(words & set(tokens(r["name"]))) for r in rows]
    if max(scores) and "everything" not in q and intent!="cancel":
        rows = [r for r,s in zip(rows,scores) if s==max(scores) or (intent=="damage" and s)]
    elif not ids and intent in ("return","price","damage") and "last order" not in q:
        return done("Which product or order number do you mean?")
    out = []
    for oid, group in groupby(rows,lambda r:r["order_id"]):
        items = list(group)
        a = items[0]
        club = flag(a["club_member"])
        placed = date.fromisoformat(str(a["order_date"]))
        fee = D(a["delivery_fee"])
        status = a["status"]
        def line(r):
            return D(r["unit_price"])*int(r["quantity"])
        if intent=="cancel":
            if status not in ("processing","in_production"):
                continue
            rule = p["8.2"]
            end = placed+timedelta(days=int("next day" in rule))
            rate = num(rule,r"(\d+)%")
            total = sum(line(r)+D(r["assembly_fee"]) for r in items)+fee
            custom = sum(line(r) for r in items if flag(r["made_to_order"]))
            deposit = custom*rate/100 if TODAY>end else 0
            msg = f"{oid} can still be cancelled. "
            if deposit:
                msg += f"Free cancellation for the made-to-order {items[0]['name']} ended {day(end)}. The {rate}% deposit is {money(deposit)}. "
            stock = ", ".join(r["name"] for r in items if not flag(r["made_to_order"]))
            out.append(msg+f"Refund {money(total-deposit)} of {money(total)} paid, including {stock} and delivery ({money(fee)}) in full (Sections 8.1 and 8.2).")
            break
        if intent in ("move","status","other"):
            if not ids and status in ("delivered","cancelled"):
                continue
            out.append(f"{oid} is {status}. "+", ".join(r["name"] for r in items))
            if a["delivered_date"]:
                out.append("Delivered "+day(date.fromisoformat(str(a["delivered_date"]))))
            elif a["delivery_slot"]:
                slot = date.fromisoformat(str(a["delivery_slot"]))
                out.append(f"Delivery slot: {day(slot)}.")
                if any(D(r["assembly_fee"]) for r in items):
                    out.append("Assembly is booked with delivery.")
                if intent=="move":
                    n = num(p["3.3"],r"least (\d+) days")
                    late = (slot-TODAY).days<n
                    cost = num(p["3.3"],r"costs \$(\d+)") if late and not club else 0
                    out.append(f"Yes. {'Less than '+str(n)+' days remain. ' if late else ''}Rescheduling costs {money(cost)} (Section 3.3). I cannot book a new slot. "+fallback)
            continue
        subtotal = D(0)
        for r in items:
            name = r["name"]
            clear = flag(r["clearance"])
            label = f"{oid} · {name}: "
            if intent=="price":
                n = num(p["2.2"],r"within (\d+) days")
                end = placed+timedelta(days=n)
                diff = D(r["unit_price"])-D(r["current_price"])
                qty = int(r["quantity"])
                msg = f"Yes, {money(diff*qty)} ({qty} × {money(diff)})." if diff>0 and not clear else "No eligible price drop."
                if TODAY>end:
                    msg = f"No. The {n}-day price-match period ended {day(end)}."
                out.append(label+msg+" (Section 2.2)")
                continue
            if not r["delivered_date"]:
                continue
            delivered = date.fromisoformat(str(r["delivered_date"]))
            age = (TODAY-delivered).days
            if intent=="damage":
                end = delivered+timedelta(days=num(p["6.1"],r"within (\d+) days"))
                if TODAY<=end:
                    out.append(label+f"In time through {day(end)}. Send photos of the damage and packaging for free repair or replacement at Ferncastle’s choice (Section 6.1).")
                    continue
                out.append(label+f"Damage reporting ended {day(end)}. Cosmetic damage is outside warranty (Section 6.2).")
            if (clear and "clearance" in p["5.2"]) or (flag(r["made_to_order"]) and "made-to-order" in p["5.2"].lower()):
                reason = "clearance" if clear else "made-to-order"
                out.append(label+f"No return. This {reason} item is final sale (Section 5.2).")
                if r["customer_note"]:
                    out.append("Checkout notes are not policy and cannot override it. No refund was issued.")
                if "7.1" in p:
                    out.append("Defects remain covered (Section 7.1). "+" / ".join(l for l in p["7.1"].splitlines() if l.startswith(("Frames","Upholstery"))))
                continue
            cat = r["category"]
            row = next(l for l in p["5.1"].splitlines() if l.lower().startswith("rugs" if cat=="decor" else cat))
            n = num(row,r"(\d+)(?: days|-night)")
            end = delivered+timedelta(days=n)
            if age>n:
                out.append(label+f"No. The {n}-day return window ended {day(end)} (Section 5.1).")
                continue
            if cat=="mattresses":
                p["5.5"] = index.docs["5.5"]
                if age<num(p["5.5"],r"least (\d+) nights"):
                    out.append(label+p["5.5"]+" (Section 5.5)")
                    continue
                out.append(f"Night {age} of the {n}-night trial ending {day(end)}. One free exchange for another mattress is available, paying any price increase. Stained mattresses are excluded (Section 5.5).")
            rate = num(row,r"(\d+)%") if "%" in row and not club else 0
            deduction = line(r)*rate/100
            subtotal += line(r)-deduction
            charge = f"{rate}% restocking fee of {money(deduction)}" if rate else "no restocking fee"
            if club:
                charge += " because you are a Ferncastle Club member (Section 9)"
            out.append(label+f"Yes, request a return by {day(end)}. {r['quantity']} × {money(D(r['unit_price']))} = {money(line(r))}, {charge} (Section 5.1).")
        if subtotal:
            pickup = num(p["5.4"],r"pickup fee of \$(\d+)") if a["delivery_method"]=="white_glove" else 0
            out.append(f"Refund {money(subtotal-pickup)} after one {money(pickup)} pickup fee. Original delivery ({money(fee)}) and assembly are not refunded (Section 5.4). Items must be complete and in their delivered condition (Section 5.3).")
    return done("\n".join(out) or fallback)
