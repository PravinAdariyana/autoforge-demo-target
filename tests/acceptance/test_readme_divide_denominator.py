from pathlib import Path
import re


def _divide_usage() -> str:
    readme = Path("README.md").read_text(encoding="utf-8")
    usage = re.search(r"(?ims)^#{1,6}\s+Usage\s*$.*?(?=^#{1,2}\s+|\Z)", readme)
    assert usage, "README must contain a Usage section"
    divide_at = usage.group(0).find("divide()")
    assert divide_at >= 0, "Usage must explicitly name divide()"
    return usage.group(0)[divide_at:]


def test_divide_documents_denominator_argument() -> None:
    section = _divide_usage()
    item = re.search(r"(?im)^\s*[-*+]\s+.*\bdenominator\b.*$", section)
    assert item, "divide() must include a list item for the denominator"
    assert re.search(r"(?i)\b(divid(?:e|ed|ing|sor)|bottom|second|number|value|by)\b", item.group(0)), (
        "the denominator list item must describe its role"
    )
