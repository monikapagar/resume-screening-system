import pymupdf

import db
import matcher

def test_skills_and_score():
    score, matched, missing = matcher.analyse("Python and SQL developer", "Need Python, SQL, Docker")
    assert matched == ["python", "sql"] and missing == ["docker"] and score > 0

def test_java_is_not_javascript():
    assert matcher.find_skills("JavaScript") == {"javascript"}

def test_pdf_and_storage(tmp_path, monkeypatch):
    doc = pymupdf.open()
    doc.new_page().insert_text((72, 72), "Python")
    assert "Python" in matcher.extract_text(doc.tobytes())
    monkeypatch.setattr(db, "PATH", str(tmp_path / "t.db"))
    db.init()
    db.save_candidate(db.add_job("Dev", "Python"), "a.pdf", 50, ["python"], [])
    assert len(db.results()) == 1
