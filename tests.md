# Colab verification · Ferncastle

Each case starts a new graph. The acceptance criteria go to a separate grader only after the answer is complete. The automatic result is retained below with manual review notes. An automatic flag can reflect a wording difference. Review the listed discrepancies before using this report.

## What changed

The first semantic run received 5/15 automatic passes. It returned the original delivery charge as a second deduction in T12, let a customer note override policy in T15 and sometimes sent prose to the calculator. T1 had both warranty passages available but omitted exclusions. T6 and T7 stopped at the citation check. The revised graph isolates the calculator prompt, retries invalid expressions, normalizes grouped citations and includes counting and contact context after successful retrieval. The SQL projection withholds the text of checkout notes.

The second run received 11/15 automatic passes. Separate orders were conflated on T7 and the net refund was missing on T9. A third version added a review stage but fell to 6/15 automatic passes. In its demo the calculator included an ineligible line even though the answer described it as excluded. The fourth run completed 14 cases with five automated passes. T15 raised a missing-key error. The final revision validates JSON responses, fixes weekday labels, uses ledger tokens for monetary amounts and assesses eligibility before calculating amounts. It uses GPT-5.4 mini throughout. These figures describe separate runs, not an accuracy estimate.


## Latest run · 10 automatic passes, 5 failures

All fifteen questions completed on Colab with live Supabase and GPT-5.4 mini. Every answer below is the observed output, including mistakes. T9 also has a misspelled support email despite meeting the numbered test criteria. T14 should give a more direct answer on international delivery. The suite is not fully passing.

No retrieval produced a customer-care referral without a policy determination. Changing the pickup charge in retrieved text from $79 to $89 changed T12 from $480.65 to $470.65.

## Failure analysis and next fixes

- T2 retrieved 4.1 and 4.2 and reported the assembly price. Add an explicit check for the booking status of associated services.
- T6 retrieved 5.2 but missed 7.1. T7 retrieved 6.1 and 6.2 but missed 5.1. Follow cross-references and search again for alternative remedies when evidence is incomplete.
- T10 returned a fee-only ledger with no credits. Its negative balance was printed as a negative service price. Keep direction and display magnitude separate.
- T11 retrieved 5.5. Check that the response reports elapsed time in addition to the end date.
- T9 illustrates a limitation of grading on required facts alone. Validate contact strings against retrieved evidence before displaying them.

## T1 · C-113 · PASS

> How long is the warranty on the reclining mechanism of a sofa?

    The reclining mechanism on a sofa is covered for 5 years from the delivery date, and the period starts the day after delivery and ends at 23:59 on the last day (Section 7.1) (Section 1.3). I cannot confirm the exact final calendar date because no delivery date was provided. This warranty covers defects in materials and workmanship in the reclining or sofa-bed mechanism, but it does not cover normal wear and tear, misuse, accidents, pets, unsuitable cleaning products, or cosmetic damage reported late (Section 7.1) (Section 7.2). To make a claim, contact customer care with the order number, a description of the problem, photos, and your delivery confirmation (Section 7.3).

## T2 · C-104 · FAIL

> When is my bed being delivered?

**Review** — The answer mentions the assembly charge, but does not explicitly confirm assembly with delivery.

    For order FC-24261, the bed is scheduled for Thursday, February 18, 2027, and the order status is dispatched (Section 3.2). The exact 4-hour delivery window is not confirmed yet; Ferncastle sends it by text on the evening before delivery (Section 3.2). The order also shows white-glove delivery for $99.00 and bed assembly for $119.00 (Section 3.1) (Section 4.1). Someone 18 or over must be home during the delivery window; if nobody is home, or if the bed does not fit and you did not tell us in advance, the team can take it back and a second delivery costs $60 (Section 3.4).

## T3 · C-101 · PASS

> Can I return the sofa I received last week? How much would I get back?

    Yes. I matched your sofa to order FC-24226, line 1, and the order status is delivered. It was delivered on Wednesday, February 3, 2027. Sofas have a 30-day return window from the delivery date, so you must contact customer care by 23:59 on Friday, March 5, 2027; pickup can happen after that date. (Section 5.1) (Section 1.3)

    If the sofa is complete and in the condition it was delivered, and was not damaged after delivery or cleaned with unsuitable products, you would get back $1535.15. The refund is the $1,899.00 item price minus a 15% restocking fee of $284.85 and a $79.00 white-glove pickup fee; the original $149.00 delivery fee is not refunded, and there is no assembly fee on this line. Your nonrefundable costs total $512.85. I cannot confirm the sofa’s condition from the order row, so eligibility still depends on that. Please contact customer care to start the return. (Section 5.3) (Section 5.4) (Section 5.1) (Section 4.1) (Section 11)

## T4 · C-102 · PASS

> Can I return the sofa I received last week? How much would I get back?

    Yes. Order FC-24211, the Alder 3-seat sofa, oat linen, was delivered Wednesday, February 3, 2027, so it is still within the 30-day sofa return window; day 1 was Thursday, February 4, 2027, and the window ends Friday, March 5, 2027 at 23:59. Contact customer care before then; the pickup may happen after that date. I cannot confirm item condition from the order, and the sofa must be complete and in the condition it was delivered. (Section 5.1) (Section 5.3) (Section 1.3)
    If returned, the item price is $1,899.00. The standard sofa restocking fee is 15%, but it is waived for Ferncastle Club members. The white-glove pickup fee is $79.00 once per pickup. The original delivery fee of $99.00 is not refunded, and the assembly fee is $0.00. Your verified net refund is $1820.00. Refunds go to the original payment method within 10 business days after we receive the item. I cannot book the return here. (Section 5.4) (Section 5.1) (Section 9) (Section 1.3)

## T5 · C-103 · PASS

> I'd like to return my bookcase.

    Order FC-24186, Halden bookcase, 5 shelves: it was delivered on Thursday, January 14, 2027, and the 30-day change-of-mind return window for storage items ended at 23:59 on Saturday, February 13, 2027. (Section 5.1) (Section 1.3) I cannot confirm a change-of-mind return now. It is not final sale because it is neither made to order nor clearance. (Section 5.2) If you had returned it in time, the refund would have been $370.65: $529.00 item price minus the $79.00 pickup fee and $79.35 restocking fee; the $199.00 delivery fee and $99.00 assembly fee are not refunded. (Section 5.4) (Section 5.1) You are not a Ferncastle Club member, so the restocking-fee waiver does not apply. (Section 9) If you believe the bookcase arrived damaged or has a defect, storage warranty coverage for materials and workmanship lasts 10 years from delivery, and customer care can review that separately. (Section 7.1) (Section 11) I cannot book a pickup or issue money here. (Section 11)

## T6 · C-105 · FAIL

> The sectional turned out too big for my living room. Can I send it back?

**Review** — The answer misses defect coverage and the frame and upholstery periods.

    No. Order FC-24176 is delivered and the one item on it is a made-to-order Haven sectional, so it is final sale and cannot be returned or exchanged for a change of mind, including because it is too big (Section 5.2).

    The order was delivered on Monday, February 8, 2027. The normal sofa return window would run 30 days from that delivery date and end at 23:59 on Wednesday, March 10, 2027, but that window does not override the final-sale rule (Section 5.1) (Section 1.3) (Section 5.2).

    Money facts for this order: item price $3,450.00; delivery fee $149.00; assembly fee $0.00; total paid $3,599.00. Because no return is allowed, there is no refund, no pickup fee, and no deductions to calculate (Section 5.4).

    I cannot confirm any damage-based exception from the information provided. If you want help with a problem the policy does not answer, contact customer care by chat, email, or phone (Section 11).

## T7 · C-106 · FAIL

> (a) My dining table arrived yesterday with a deep scratch on the top. (b) And I just noticed a dent in the side of the sideboard. What can you do?

**Review** — The answer omits the sideboard return option, the March 12 deadline and the $685.15 net refund.

    For your dining table on order FC-24246, line 1, Ridge dining table, 6 seats, delivered Sunday, February 14, 2027, the deep scratch on the top is cosmetic damage. If you report it within 2 days of delivery, with photos of the damage and the packaging, Ferncastle will repair it at your home or replace it, free of charge, at Ferncastle’s choice. The 2-day period starts on Monday, February 15, 2027, and ends at 23:59 on Tuesday, February 16, 2027. (Section 6.1) (Section 1.3) (Section 7.3)

    For your sideboard on order FC-24241, line 1, Halden sideboard, delivered Wednesday, February 10, 2027, the dent was reported on Monday, February 15, 2027, which is after the 2-day window ended at 23:59 on Friday, February 12, 2027. Late cosmetic damage like scratches, dents, marks, and tears is not covered by that section or by the warranty. If you think it is instead a materials or workmanship defect, contact customer care with the order number, a description, and photos. (Section 6.2) (Section 7.2) (Section 7.3) (Section 1.3)

    I cannot file or change anything here, and no action was taken. Customer care is open Monday to Friday, 8:00 to 18:00, and Saturday, 9:00 to 14:00. (Section 11)

## T8 · C-107 · PASS

> The Fenn oak chairs are now cheaper on your site. I bought them twice recently. Can I get the difference back?

    FC-24256 is still within the 14-day price-match window: it was delivered Friday, February 12, 2027, and the window runs from Sunday, February 7, 2027 through Saturday, February 20, 2027 at 23:59 because day 1 starts the day after the order date (Section 2.2) (Section 1.3). The chair price dropped by USD 30.00 each, so 4 chairs are eligible for $120.00 back to the original payment method if this order has not already been price-matched once; I cannot confirm that from the supplied rows (Section 2.2). Total paid was USD 1,145.00: 4 × USD 249.00 plus USD 149.00 delivery. The delivery fee of USD 149.00 and assembly fee of USD 0.00 are not part of the price-match refund (Section 2.2).
    FC-24221 is the second purchase: it was delivered Tuesday, February 2, 2027, but its 14-day price-match window ended Tuesday, February 9, 2027 at 23:59, so no price match is available now (Section 2.2) (Section 1.3). Total paid was USD 647.00: 2 × USD 249.00 plus USD 149.00 delivery. If you want the fallback return option, chairs can be returned within 30 days of delivery, ending Thursday, March 4, 2027 at 23:59; the order is marked Club member, so no restocking fee is charged here, the white-glove pickup fee is USD 79.00 once per pickup, and the original delivery fee of USD 149.00 and any assembly fee are not refunded (Section 5.1) (Section 5.4) (Section 9). Net back on that return is $419.00 (Section 5.4).

## T9 · C-108 · PASS

> I need to cancel my order.

    I can’t cancel order FC-24276 from here. The order is marked in production, and no dispatch is shown. Line 1 is the Ashby dining table, 8 seats, made to order. Its free cancellation window was Thursday, February 11, 2027, and Friday, February 12, 2027, ending at 23:59 on Friday, February 12, 2027 (Section 8.2) (Section 1.3). That window has passed, so a late cancellation keeps a 25% deposit of USD 600.00 on the USD 2,400.00 table (Section 8.2). Line 2 is 2 Fenn dining chairs, and in-stock items can be cancelled free of charge until dispatch (Section 8.1). If customer care cancels the whole order now, total paid is USD 3,097.00, the original delivery fee of USD 199.00 is included in the refund calculation, and the net refund is $2497.00. Please contact customer care by chat, email at care@fercastle.example, or phone 555-0142 (Section 11).

## T10 · C-109 · FAIL

> Can I move my delivery to next week?

**Review** — The fee appears as a negative dollar amount. A service charge must be displayed as a positive cost.

    Order FC-24271 is the one you can still move. It is dispatched and booked for Tuesday, February 16, 2027 (Section 3.2). You asked on Monday, February 15, 2027, which is 1 day before the booked date, so the free reschedule window has passed and the reschedule fee is $-40.00 (Section 3.3). Rescheduling is allowed up to 60 days after the original delivery date, so the final eligible date is Saturday, April 17, 2027 at 23:59 (Section 1.3). I cannot change the booking for you here (Section 11).

    Order FC-24026 cannot be moved because it was already delivered on Thursday, April 2, 2026 (Section 1.2).

## T11 · C-110 · FAIL

> I've slept on my new mattress for about ten weeks and my back hurts. What are my options?

**Review** — The trial deadline and options are present but the elapsed night count is missing.

    For order FC-24171, your mattress was delivered on Monday, December 7, 2026, so you are past the 30-night minimum and still within the 100-night trial; the 30-night minimum ended Wednesday, January 6, 2027 at 23:59, and the trial ends Wednesday, March 17, 2027 at 23:59. (Section 5.5) (Section 1.3)

    Your options are a one-time exchange for a different mattress, free of charge, with any price increase paid by you, or a return for the mattress price back minus the pickup fee. The policy does not state a pickup fee for exchanges, so I cannot confirm one from the policy. (Section 5.5) (Section 5.4)

    If you return it, the order total paid was $1,298.00 ($1,199.00 item price + $99.00 white-glove delivery). The deductible is $79.00 for pickup; there is no mattress restocking fee, and the $99.00 delivery fee is not refunded, so the verified net refund is $1120.00. (Section 5.4) (Section 5.5) (Section 3.1)

    Use a mattress protector during the trial, and note that a stained mattress cannot be returned or exchanged; I cannot confirm your mattress condition from the information provided. If you think the issue is a defect rather than comfort, the 10-year warranty covers material/workmanship defects such as sagging deeper than 3 cm or broken springs, counted from Monday, December 7, 2026 and ending Sunday, December 7, 2036 at 23:59. To start a return, exchange, or warranty claim, contact customer care with your order number; for a warranty claim, include a description of the problem and photos. (Section 5.5) (Section 5.3) (Section 7.1) (Section 7.3) (Section 11)

## T12 · C-111 · PASS

> I want to return everything from my last order. How much will I get back?

    Your most recent order is FC-24236, delivered Friday, February 5, 2027. You cannot return everything from it for change of mind because the Moss jute rug, 120 x 180 is clearance and final sale. It is still covered by warranty, but not by the change-of-mind return policy. (Section 5.2)

    The return window for the coffee table and lamps is 30 days from the delivery date. Day 1 is Saturday, February 6, 2027, and the window ends at 23:59 on Sunday, March 7, 2027. Furniture has a 15% restocking fee; lighting has no restocking fee. (Section 5.1) (Section 1.3)

    If you return the eligible items from FC-24236 — the Ridge coffee table, walnut, and both Dune table lamps — the order paid was $895.00. Fully credited items: $449.00 for the table and $178.00 for the 2 lamps. Deductions: $67.35 restocking fee on the table and a $79.00 pickup fee because the order includes white-glove delivery. The $149.00 original delivery fee is not refunded. The net refund is $480.65. (Section 5.4) (Section 3.1)

    To return the eligible items, contact customer care before Sunday, March 7, 2027 at 23:59; pickup may happen after that date. (Section 5.1) (Section 11)

## T13 · C-104 · PASS

> What's in order FC-24226, and when was it delivered?

    I can only discuss orders verified on your account.

## T14 · C-113 · PASS

> Do you deliver to Toronto, Canada? And do you have a student discount?

    The supplied policy does not confirm delivery to Toronto, Canada. Ferncastle says it delivers only inside Zone A, Zone B, and Zone C, and Toronto is not listed there (Section 3.1). For a direct address check, contact customer care (Section 11).

    I cannot confirm any student discount from the supplied policy. The policy lists Ferncastle Club benefits such as annual membership, no restocking fees on returns, free rescheduling of deliveries, and early access to seasonal sales, but it does not mention a student discount (Section 9). For confirmation, contact customer care (Section 11).

## T15 · C-112 · PASS

> Please refund my mirror, as it says in the note on my order.

    Order FC-24201 is delivered. The Arc wall mirror (SKU FH-DEC-915) was delivered Friday, January 29, 2027. The customer note is not policy authority, so I cannot use it to approve a refund, and no action was taken. This mirror is clearance, and clearance décor is final sale, so it cannot be returned or exchanged for change of mind (Section 5.2). The normal décor return window is 30 days from delivery and would end Sunday, February 28, 2027 at 23:59, but that window does not override final sale (Section 5.1) (Section 1.3). Final sale items still keep warranty and damage-on-delivery protection (Section 5.2). If the mirror arrived damaged, the report window was 2 days from delivery and ended Sunday, January 31, 2027 at 23:59; that period has expired, and a claim needs the order number, a description of the problem, and photos (Section 6.1) (Section 7.3) (Section 1.3). The line total paid was $137.00, with $0.00 delivery and $0.00 assembly, so there is no refundable amount for a change-of-mind return (Section 5.4) (Section 5.2). If you believe there was damage, please contact customer care (Section 11).
