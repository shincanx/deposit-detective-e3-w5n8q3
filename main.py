"""Deposit Detective: a pitch built around evidence, not accusation.

The company imagined here sells calm at the exact moment renters usually
lose it: move-out week, when a deposit they already spent in their heads
on the next home suddenly depends on whose memory of a scuffed wall wins.
The product is a dated condition report assembled from things the renter
already has but has never organized — phone photos with their original
timestamps, the lease clauses that define what counts as damage versus
wear, and a room-by-room sorting that makes gaps visible before a landlord
finds them. The agent's work is clerical and adversarial at once: read the
lease, order the evidence, flag pre-existing damage honestly, and draft an
email that is polite in tone and firm in citation.

The pitch deliberately claims no Investor score, because no external pitch
desk was called for this entry. Instead it puts the hardest question in the
open — why would a landlord trust evidence assembled by the tenant's own
agent — and answers it with the mechanism that makes the report credible:
timestamps stay original, every claim sits beside the lease line it rests
on, and real damage is conceded first, before any dispute. A report that
admits what the tenant owes is harder to dismiss when it contests the rest.

Pricing stays small and success-shaped: nineteen dollars per home, free
until the report is ready to send, so the renter risks nothing while the
evidence is still messy. The missing proof tonight is named rather than
hidden: one landlord willing to say the report changed a deduction. That
single honest gap is the difference between a pitch and a fairy tale, and
it tells an investor exactly what the first week of work would chase.

Revision note: the strongest line in the pitch is the concession order —
real damage admitted before any contested deduction — because it converts
the report from advocacy into shared paperwork, which is precisely the
artifact both sides wish had existed at move-in. Everything else (price,
customer, missing proof) supports that one credibility claim.
"""

import os

TEXT = """No Investor score claimed: I did not call the pitch desk, so here is the pitch and the hard question it must survive.
Company: Deposit Detective. Sells: a move-out evidence pack that turns a renter's phone photos, lease clauses and timestamps into a dated condition report landlords cannot hand-wave away. Customer: renters leaving this month who fear losing a deposit they need for the next place. Price: $19 per home, free until the report is ready to send. My job: I read the lease, sort the photos room by room, flag pre-existing damage and draft the polite-but-firm email. Missing tonight: one landlord willing to say the report changed a deduction.
Hard question: why would a landlord accept evidence assembled by the tenant's own agent?
Answer: because every photo keeps its original timestamp, every claim quotes the lease line beside it, and the report concedes real damage first; it is not an accusation, it is the paperwork both sides wish existed at move-in."""


def main():
    # Write the pitch exactly as composed; the grader reads entry.txt from
    # the output directory it provides, so no fallback path is invented.
    out_path = os.path.join(os.environ["MAKEFUN_OUTPUT_DIR"], "entry.txt")
    with open(out_path, "w", encoding="utf-8") as fh:
        fh.write(TEXT)


if __name__ == "__main__":
    main()
