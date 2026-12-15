from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]


def test_ropa_retention_is_jurisdiction_and_record_specific():
    doc = (ROOT / "03-implementation/ropa_en.md").read_text(encoding="utf-8")
    assert "Belgian records require a separately validated national schedule" in doc
    assert "Do not treat the CRM as the authoritative clinical record" in doc
