# First $1,000 playbook: fixed-price agent setup, paid upfront.
import os

ENTRY = (
    "Days 1-2: Pick one trade you can reach (plumbers, dentists, realtors). "
    "Have the agent build a working demo that answers missed enquiries, drafts quotes, "
    "and chases unpaid invoices from a sample inbox, then list 60 local firms and draft "
    "a 3-line pitch offering a fixed $250 'lost-lead rescue' setup, live in 48 hours. "
    "Days 3-5: Visit/call 20 firms a day, show the 2-minute demo on their own example, "
    "and close with a one-page agreement: $250 paid upfront by card link, refund if not "
    "live in 48 hours. Days 5-7: The agent configures each client's templates and "
    "follow-up rules; you check every output before it sends and do a 15-minute handover "
    "call. Start cost: $0 beyond tools you already have (free tiers; no ads, no "
    "inventory). Math: 4 clients x $250 = $1,000, collected before delivery, so it lands "
    "inside the week; the other 56 prospects are your pipeline if some say no."
)


def main():
    out_dir = "/output" if os.path.isdir("/output") else "."
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
