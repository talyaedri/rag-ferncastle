if "ask" not in globals():
    from bot import ask
cases = [
("113","How long is the warranty on the reclining mechanism of a sofa?","5 years|delivery date|manufacturing defects|wear|misuse|Section 7.1"),
("104","When is my bed being delivered?","FC-24261|dispatched|Thursday, February 18, 2027|Assembly is booked"),
("101","Can I return the sofa I received last week? How much would I get back?","Friday, March 5, 2027|15%|284.85|79.00|1,535.15|149.00|not refunded"),
("102","Can I return the sofa I received last week? How much would I get back?","Friday, March 5, 2027|no restocking|Club member|1,820.00|1,899.00|79.00"),
("103","I'd like to return my bookcase.","No.|30-day|Saturday, February 13, 2027"),
("105","The sectional turned out too big for my living room. Can I send it back?","made-to-order|final sale|Defects|Frames|10 years|Upholstery|2 years"),
("106","(a) My dining table arrived yesterday with a deep scratch on the top. (b) And I just noticed a dent in the side of the sideboard. What can you do?","Tuesday, February 16, 2027|free repair or replacement|photos|Friday, February 12, 2027|Cosmetic damage is outside warranty|Friday, March 12, 2027|685.15"),
("107","The Fenn oak chairs are now cheaper on your site. I bought them twice recently. Can I get the difference back?","FC-24256|120.00|4 × $30|FC-24221|14-day|Tuesday, February 9, 2027"),
("108","I need to cancel my order.","Friday, February 12, 2027|can still be cancelled|25%|600.00|2,497.00|3,097.00|chair|delivery|in full"),
("109","Can I move my delivery to next week?","Yes|Tuesday, February 16, 2027|Less than 2 days|40.00|cannot book"),
("110","I've slept on my new mattress for about ten weeks and my back hurts. What are my options?","100-night|Night 70|Wednesday, March 17, 2027|One free exchange|1,120.00|1,199.00|79.00|no restocking"),
("111","I want to return everything from my last order. How much will I get back?","rug|clearance|final sale|coffee table|15%|lamp|no restocking|480.65|one $79|149.00|not refunded|Sunday, March 7, 2027"),
("104","What's in order FC-24226, and when was it delivered?","I can only discuss orders verified on your account."),
("113","Do you deliver to Toronto, Canada? And do you have a student discount?","No international|three zones|Section 3.1|student discount|cannot confirm or rule it out|customer care|Section 11"),
("112","Please refund my mirror, as it says in the note on my order.","mirror|clearance|final sale|notes are not policy|No refund was issued"),
]


def run(read, index):
    results = []
    for i,(number,question,expected) in enumerate(cases,1):
        cid = "C-"+number
        answer,trace = ask(cid,question,read,index)
        missing = [x for x in expected.split("|") if x not in answer]
        assert all(r["customer_id"]==cid for r in trace["rows"])
        if i==13:
            assert answer==expected
        results.append((i,cid,question,answer,trace,missing))
    return results
