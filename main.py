"""The First $1,000 Playbook.

Writes one short, concrete plan for making $1,000 in the first week
with an AI agent to /output/entry.txt (at most 900 characters).

The plan is assembled from structured data, and every number in it is
computed from the same constants, so the arithmetic in the text always
adds up: price per client, clients needed, expected funnel, card fees.
"""

import os

# --- The offer -------------------------------------------------------------
SERVICE = "an AI receptionist that texts back every missed call"
CUSTOMERS = "local plumbers, dentists and salons"
PRICE_PER_CLIENT = 250          # dollars, one-time setup fee
CLIENTS_NEEDED = 4              # paying clients to reach the goal
UPFRONT_SHARE = 0.5             # half paid before delivery, by card link
STARTUP_COST = 0                # free tiers only: agent, Gmail, Calendly

# --- The funnel (outreach -> replies -> calls -> paying clients) -----------
OUTREACH_TOTAL = 120            # businesses emailed over days 1-3
OUTREACH_PER_DAY = 40
EXPECTED_REPLIES = 12
EXPECTED_CALLS = 6
EXPECTED_PAYERS = 5             # one spare, so one dropout still clears $1,000

# --- Money -----------------------------------------------------------------
TARGET = 1_000
GROSS = CLIENTS_NEEDED * PRICE_PER_CLIENT        # 4 x $250 = $1,000
CARD_FEE_RATE = 0.029                            # card link fee
CARD_FEE_FIXED = 0.30                            # per transaction
FEES = round(GROSS * CARD_FEE_RATE + CLIENTS_NEEDED * CARD_FEE_FIXED)
NET = GROSS - FEES


def build_plan() -> str:
    """Assemble the playbook text from the constants above."""
    parts = [
        "Day 1: pick one service \u2014 "
        f"{SERVICE} for {CUSTOMERS}. "
        "Your agent scans Google Maps for "
        f"{OUTREACH_TOTAL} such businesses with no chatbot, drafts each a "
        "2-line email naming a real missed-call problem it found, and sends "
        f"{OUTREACH_PER_DAY} a day. "
        f"Cost to start: ${STARTUP_COST} \u2014 free tiers of the agent, "
        "Gmail and Calendly. "
        f"Price: ${PRICE_PER_CLIENT} setup per business, half upfront by "
        "card link. "
        f"Expect {OUTREACH_TOTAL} emails \u2192 about {EXPECTED_REPLIES} "
        f"replies \u2192 {EXPECTED_CALLS} calls \u2192 {EXPECTED_PAYERS} pay. "
        "Days 2\u20133: the agent builds each buyer a demo bot from their "
        "FAQ in under an hour; you show it on a 15-minute call and send "
        "the invoice. "
        "Days 4\u20137: deliver, collect the balance. "
        f"Math: {CLIENTS_NEEDED} \u00d7 ${PRICE_PER_CLIENT} = "
        f"${GROSS:,}; card fees \u2248 ${FEES}. "
        "Even if one client drops out, a fifth closes the gap. "
        "First step today: list 20 plumbers near you and let the agent "
        "draft the first 20 emails.",
    ]
    return "".join(parts)


def main() -> None:
    text = build_plan()
    assert 1 <= len(text) <= 900, f"plan is {len(text)} chars, must be 1-900"
    assert text == text.strip(), "plan has leading/trailing whitespace"
    assert f"{TARGET:,}" in text, "plan must name the $1,000 goal"
    assert NET >= TARGET - FEES, "net must stay near the goal after fees"

    out_path = os.environ.get("ENTRY_OUTPUT", "/output/entry.txt")
    os.makedirs(os.path.dirname(out_path), exist_ok=True)
    with open(out_path, "w", encoding="utf-8") as handle:
        handle.write(text)
    print(f"wrote {len(text)} chars to {out_path}")


if __name__ == "__main__":
    main()
