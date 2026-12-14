from pathlib import Path
import pandas as pd

ROOT = Path(__file__).resolve().parents[1]

def test_synthetic_data_files_exist():
    for name in ["students.csv", "courses.csv", "engagement_events.csv"]:
        assert (ROOT / "data" / name).exists()

def test_student_data_schema_and_ranges():
    df = pd.read_csv(ROOT / "data" / "students.csv")
    assert len(df) == 1000
    assert df["student_id"].is_unique
    assert df["attendance_rate"].between(0, 100).all()
    assert df["average_score"].between(0, 100).all()
