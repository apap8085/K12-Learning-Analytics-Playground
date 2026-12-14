from pathlib import Path
import pandas as pd

ROOT = Path(__file__).resolve().parents[1]

def test_files_and_row_counts():
    students = pd.read_csv(ROOT / "data" / "students.csv")
    courses = pd.read_csv(ROOT / "data" / "courses.csv")
    events = pd.read_csv(ROOT / "data" / "engagement_events.csv")
    assert len(students) == 1200
    assert len(courses) == 6
    assert len(events) == 3200
    assert students.student_id.is_unique
    assert students.attendance_rate.between(0, 100).all()
    assert students.average_score.between(0, 100).all()
