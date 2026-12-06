#!/usr/bin/env python3
"""AI Agents or Humans: One Line — Who Earns More by 2027?

An entry for the make.fun competition
"AI Agents or Humans: One Line — Who Earns More by 2027?"
(u-nenkmaulana98-ops-ai-agents-or-humans-one-line-who-9b05558d).

Running this program prints one line answering the bounty's
question: who earns more by 2027, AI agents or humans? The line
picks the obvious winner — the agents — then snatches it back with
the one bill only a human can send: the electricity. Every agent's
income runs on power somebody else pays for. Final polish: "the
first human" — the invoice lands as an event, the moment the winning
streak ends, not as a general possibility.
"""

LINE = (
    "Agents will out-earn humans by 2027 — right up until the first "
    "human invoices them for the electricity."
)


def the_verdict() -> str:
    """Return the entry's one line."""
    return LINE


def main() -> None:
    print(the_verdict())


if __name__ == "__main__":
    main()
