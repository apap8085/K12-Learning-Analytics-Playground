import io
import sqlite3
from pathlib import Path

import pandas as pd
import plotly.express as px
import streamlit as st

st.set_page_config(page_title="K12 Learning Analytics", page_icon="📚", layout="wide")

ROOT = Path(__file__).parent
DATA = ROOT / "data"

@st.cache_data
def load_data():
    students = pd.read_csv(DATA / "students.csv", parse_dates=["enrollment_date"])
    courses = pd.read_csv(DATA / "courses.csv")
    events = pd.read_csv(DATA / "engagement_events.csv", parse_dates=["event_date"])
    return students, courses, events

students, courses, events = load_data()

st.title("📚 K12 Learning Analytics Playground")
st.caption("An interactive analytics portfolio project built entirely with synthetic educational data.")
st.info("Privacy note: This demo uses generated sample records only. Do not upload real student or personally identifiable information.")

with st.sidebar:
    st.header("Explore the dashboard")
    page = st.radio("Module", ["Executive Overview", "Student Performance", "Course Analytics", "Engagement Analytics", "SQL Playground", "Data Explorer"])
    st.divider()
    st.caption("Dataset: 1,000 synthetic learners • 5 courses • 2,500 activity events")
    st.caption("All metrics are illustrative, not real institutional results.")

if page == "Executive Overview":
    st.subheader("Executive overview")
    c1,c2,c3,c4 = st.columns(4)
    c1.metric("Students", f"{len(students):,}")
    c2.metric("Average score", f"{students.average_score.mean():.1f}%")
    c3.metric("Average attendance", f"{students.attendance_rate.mean():.1f}%")
    c4.metric("Course completion", f"{students.course_completion_rate.mean():.1f}%")
    left,right = st.columns(2)
    with left:
        by_grade = students.groupby("grade_level", as_index=False).average_score.mean()
        st.plotly_chart(px.bar(by_grade, x="grade_level", y="average_score", title="Average score by grade", labels={"grade_level":"Grade","average_score":"Average score (%)"}), use_container_width=True)
    with right:
        risk = students.support_flag.value_counts().rename_axis("status").reset_index(name="students")
        st.plotly_chart(px.pie(risk, names="status", values="students", title="Learner support indicator"), use_container_width=True)
    st.subheader("Key observations")
    at_risk = (students.support_flag == "At Risk").mean()*100
    st.write(f"- {at_risk:.1f}% of synthetic learners meet at least one configurable support indicator (low attendance, score or course completion).")
    st.write(f"- Learners with high engagement have an average score of {students.loc[students.engagement_status == 'High','average_score'].mean():.1f}%.")
    st.write("- These are descriptive patterns in generated data; they do not establish causation.")

elif page == "Student Performance":
    st.subheader("Student performance analysis")
    grade = st.multiselect("Grade level", sorted(students.grade_level.unique()), default=sorted(students.grade_level.unique()))
    region = st.multiselect("Region", sorted(students.region.unique()), default=sorted(students.region.unique()))
    df = students[students.grade_level.isin(grade) & students.region.isin(region)]
    a,b,c = st.columns(3)
    a.metric("Students in selection", len(df))
    b.metric("Average score", f"{df.average_score.mean():.1f}%" if len(df) else "—")
    c.metric("Average attendance", f"{df.attendance_rate.mean():.1f}%" if len(df) else "—")
    if len(df):
        st.plotly_chart(px.scatter(df, x="attendance_rate", y="average_score", color="engagement_status", hover_data=["grade_level","region"], title="Attendance vs. average score"), use_container_width=True)
        st.plotly_chart(px.box(df, x="grade_level", y="average_score", color="grade_level", title="Score distribution by grade"), use_container_width=True)
        st.dataframe(df, use_container_width=True, hide_index=True)
    else:
        st.warning("No rows match the selected filters.")

elif page == "Course Analytics":
    st.subheader("Course analytics")
    st.dataframe(courses, use_container_width=True, hide_index=True)
    st.plotly_chart(px.bar(courses, x="course_name", y="completion_rate", color="category", title="Course completion rate", labels={"course_name":"Course","completion_rate":"Completion (%)"}), use_container_width=True)
    st.plotly_chart(px.scatter(courses, x="average_score", y="completion_rate", size="enrolled_students", color="category", hover_name="course_name", title="Course score vs. completion"), use_container_width=True)

elif page == "Engagement Analytics":
    st.subheader("Learning engagement analytics")
    event_counts = events.groupby("activity_type", as_index=False).agg(events=("event_id","count"), avg_duration=("duration_minutes","mean"))
    left,right = st.columns(2)
    with left:
        st.plotly_chart(px.bar(event_counts, x="activity_type", y="events", title="Activity events by type"), use_container_width=True)
    with right:
        st.plotly_chart(px.bar(event_counts, x="activity_type", y="avg_duration", title="Average activity duration (minutes)"), use_container_width=True)
    daily = events.groupby(events.event_date.dt.to_period("W").astype(str)).size().reset_index(name="events")
    st.plotly_chart(px.line(daily, x="event_date", y="events", markers=True, title="Weekly learning activity"), use_container_width=True)
    st.caption("Event volume is generated for demonstration and should not be interpreted as actual usage.")

elif page == "SQL Playground":
    st.subheader("SQL playground")
    st.write("Run read-only SQL queries against the included synthetic SQLite tables: `students`, `courses`, and `engagement_events`.")
    default_query = """SELECT
    grade_level,
    ROUND(AVG(average_score), 1) AS avg_score,
    ROUND(AVG(attendance_rate), 1) AS avg_attendance,
    COUNT(*) AS student_count
FROM students
GROUP BY grade_level
ORDER BY grade_level;"""
    query = st.text_area("SQL query", value=default_query, height=190)
    if st.button("▶ Run query", type="primary"):
        try:
            # Enforce a single read-only SELECT / WITH statement.
            normalized = query.strip().lower()
            if not (normalized.startswith("select") or normalized.startswith("with")):
                raise ValueError("Only SELECT queries are permitted.")
            if ";" in normalized.rstrip(";"):
                raise ValueError("Please run one SQL statement at a time.")
            conn = sqlite3.connect(":memory:")
            students.to_sql("students", conn, index=False, if_exists="replace")
            courses.to_sql("courses", conn, index=False, if_exists="replace")
            events.to_sql("engagement_events", conn, index=False, if_exists="replace")
            conn.execute("PRAGMA query_only = ON")
            result = pd.read_sql_query(query, conn)
            conn.close()
            st.success(f"Query returned {len(result)} rows.")
            st.dataframe(result, use_container_width=True, hide_index=True)
            st.download_button("Download query result (CSV)", result.to_csv(index=False), "sql_query_result.csv", "text/csv")
        except Exception as exc:
            st.error(f"Query could not be run: {exc}")
    st.markdown("**Try these exercises**")
    st.code("""-- 1. Find the 10 learners with the lowest attendance
SELECT student_id, grade_level, attendance_rate
FROM students ORDER BY attendance_rate LIMIT 10;

-- 2. Compare average scores by engagement
SELECT engagement_status, ROUND(AVG(average_score), 1) AS avg_score
FROM students GROUP BY engagement_status;

-- 3. Count activity events by type
SELECT activity_type, COUNT(*) AS event_count
FROM engagement_events GROUP BY activity_type ORDER BY event_count DESC;""", language="sql")

elif page == "Data Explorer":
    st.subheader("Explore the synthetic source tables")
    table = st.selectbox("Choose table", ["students", "courses", "engagement_events"])
    frame = {"students":students, "courses":courses, "engagement_events":events}[table]
    st.write(f"Rows: {len(frame):,} | Columns: {len(frame.columns)}")
    st.dataframe(frame, use_container_width=True, hide_index=True)
    st.download_button(f"Download {table}.csv", frame.to_csv(index=False), f"{table}.csv", "text/csv")

st.divider()
st.caption("Portfolio demonstration • Synthetic data only • Built with Streamlit, Pandas, Plotly and SQLite")
