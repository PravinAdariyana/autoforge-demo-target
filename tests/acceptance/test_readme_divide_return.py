from pathlib import Path
import re


def test_divide_documents_returned_quotient() -> None:
    readme = Path("README.md").read_text(encoding="utf-8")
    usage = re.search(r"(?ims)^#{1,6}\s+Usage\s*$.*?(?=^#{1,2}\s+|\Z)", readme)
    assert usage, "README must contain a Usage section"
    divide_at = usage.group(0).find("divide()")
    assert divide_at >= 0, "Usage must explicitly name divide()"
    divide_docs = usage.group(0)[divide_at:]
    item = re.search(r"(?im)^\s*[-*+]\s+.*\bquotient\b.*$", divide_docs)
    assert item, "divide() must include a list item for the returned quotient"
    assert re.search(r"(?i)\b(return|result|output|produce|yield)\w*\b", item.group(0)), (
        "the quotient list item must identify it as divide()'s return value"
    )
