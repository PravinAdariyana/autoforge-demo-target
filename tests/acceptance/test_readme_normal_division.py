from pathlib import Path
import re


README = Path(__file__).resolve().parents[2] / "README.md"


def test_readme_documents_normal_division_usage() -> None:
    text = README.read_text(encoding="utf-8")

    assert re.search(r"^##+\s+Usage\s*$", text, re.MULTILINE | re.IGNORECASE)
    assert re.search(
        r"from\s+demo_target\.calculator\s+import\s+divide",
        text,
    )

    example = re.search(
        r"divide\(\s*(-?\d+(?:\.\d+)?)\s*,\s*(-?\d+(?:\.\d+)?)\s*\)"
        r"[^\n]*(?:#\s*(?:=>\s*)?|==\s*|->\s*)"
        r"(-?\d+(?:\.\d+)?)",
        text,
    )
    assert example, "Usage must show a normal divide call and its expected result"

    dividend, divisor, expected = map(float, example.groups())
    assert divisor != 0
    assert dividend / divisor == expected
