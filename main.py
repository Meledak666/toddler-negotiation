"""A tiny negotiator makes a very serious bedtime offer."""

import pathlib

PEAS_AND_BLANKIE = "Mommy, 3 more peas plus Teddy gets my blankie for 5 minutes,"
BEDTIME_TERMS = "so bedtime moves to 7:17 and you get 2 crackers"
GRANDMA_CLAUSE = "or I call Grandma, my lawyer."


def assemble_offer() -> str:
    return f"{PEAS_AND_BLANKIE} {BEDTIME_TERMS}—{GRANDMA_CLAUSE}"


def verify_offer(text: str) -> str:
    if len(text) > 140 or "\n" in text:
        raise ValueError("the toddler's offer must fit on one short line")
    return text


def deliver() -> None:
    output = pathlib.Path("/output/entry.txt")
    output.parent.mkdir(parents=True, exist_ok=True)
    output.write_text(verify_offer(assemble_offer()) + "\n", encoding="utf-8")


deliver()
