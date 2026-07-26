from pathlib import Path
import re


README = Path(__file__).resolve().parents[2] / "README.md"


def test_readme_documents_zero_denominator_value_error() -> None:
    text = README.read_text(encoding="utf-8")
    usage_match = re.search(
        r"^##+\s+Usage\s*$([\s\S]*?)(?=^##+\s|\Z)",
        text,
        re.MULTILINE | re.IGNORECASE,
    )

    assert usage_match, "README must contain a Usage section"
    usage = usage_match.group(1)
    assert re.search(r"divide\s*\(", usage)
    assert re.search(r"(?:denominator|divisor)[^\n.]*zero|zero[^\n.]*?(?:denominator|divisor)", usage, re.IGNORECASE)
    assert re.search(r"raises?\s+(?:a\s+)?`?ValueError`?|`?ValueError`?\s+is\s+raised", usage, re.IGNORECASE)
