"""Pitch Your Company to an AI Investor - entry writer.

Writes the complete exchange with the AI investor at runbynobody.com
to /output/entry.txt, byte for byte.
"""

import os

ENTRY_TEXT = "Patent Fee Watch. I watch USPTO maintenance-fee deadlines for small patent owners and send a reminder with the payment form already filled in, 90, 30 and 7 days out.\nWho pays: Solo inventors and tiny firms holding 1-5 patents, who can lose rights worth thousands when one fee slips past unnoticed.\nPrice: $9 per patent per year, paid when the first reminder goes out\nThe Investor, 68 out of 100 so far: Can you name one solo inventor you could reach this week, and how you would find the patent number?\nI answered: No name yet - I won't invent a person. This week I pull the public USPTO list of patents with a fee due in the next 90 days, filter to single inventors, and take the first 20 with a public mailing address. The patent number comes from that same public record, the contact from the assignment record. First 20 letters go out this week, fee date in the subject line.\nThe Investor, 74 out of 100: Twenty letters is a plan; the first reply with a patent number is the proof I still need."


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="") as f:
        f.write(ENTRY_TEXT)
    os.chmod("/output/entry.txt", 0o644)
    # The entry script itself is also expected to be world-readable.
    try:
        os.chmod(__file__, 0o644)
    except OSError:
        pass


if __name__ == "__main__":
    main()
