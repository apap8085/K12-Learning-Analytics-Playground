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
st.caption("Interactive portfolio project using generated educational data.")
st.info("Privacy note: This demo uses synthetic sample records only. Do not upload real student or personally identifiable information.")

with st.sidebar:
    st.header("Explore the dashboard")
    page = st.radio("Module", [
        "Executive Overview", "Business Insights", "Student Performance",
        "Course Analytics", "Engagement Analytics", "SQL Playground",
        "SQL Challenges", "Executive Reports", "Data Explorer"
    ])
    st.divider()
    st.caption(f"Dataset: {len(students):,} synthetic learners • {len(courses)} courses • {len(events):,} activity events")
    st.caption("All metrics are illustrative, not real institutional results.")

def make_sql_connection():
    conn = sqlite3.connect(":memory:")
    students.to_sql("students", conn, index=False, if_exists="replace")
    courses.to_sql("courses", conn, index=False, if_exists="replace")
    events.to_sql("engagement_events", conn, index=False, if_exists="replace")
    conn.execute("PRAGMA query_only = ON")
    return conn

def build_executive_report():
    out = io.BytesIO()
    with pd.ExcelWriter(out, engine="openpyxl") as writer:
        students.to_excel(writer, sheet_name="Student Summary", index=False)
        courses.to_excel(writer, sheet_name="Course Summary", index=False)
        events.to_excel(writer, sheet_name="Engagement Events", index=False)
        kpis = pd.DataFrame({
            "Metric":["Learners","Average score (%)","Average attendance (%)","Average completion (%)","At-risk indicator (%)"],
            "Value":[len(students),round(students.average_score.mean(),1),round(students.attendance_rate.mean(),1),
                     round(students.course_completion_rate.mean(),1),round((students.support_flag=="At Risk").mean()*100,1)]
        })
        kpis.to_excel(writer, sheet_name="Executive KPIs", index=False)
    return out.getvalue()

def business_insights():
    st.subheader("Business insights for school administrators")
    at_risk = students[students.support_flag == "At Risk"]
    low_att = students[students.attendance_rate < 70]
    low_completion = students[students.course_completion_rate < 55]
    high_eng = students[students.engagement_status == "High"]
    low_eng = students[students.engagement_status == "Low"]
    grade_summary = students.groupby("grade_level", as_index=False).agg(
        learners=("student_id","count"), avg_score=("average_score","mean"),
        avg_attendance=("attendance_rate","mean"), avg_completion=("course_completion_rate","mean"))
    weakest_grade = grade_summary.sort_values("avg_score").iloc[0]
    weakest_course = courses.sort_values("completion_rate").iloc[0]
    c1,c2,c3 = st.columns(3)
    c1.metric("Learners flagged for review", f"{len(at_risk):,}", f"{len(at_risk)/len(students)*100:.1f}% of sample")
    c2.metric("Attendance below 70%", f"{len(low_att):,}")
    c3.metric("Completion below 55%", f"{len(low_completion):,}")
    st.markdown("### Findings from this synthetic sample")
    findings = [
        f"**Learner support:** {len(at_risk)} learners ({len(at_risk)/len(students)*100:.1f}%) meet the demo's review rule: attendance below 70%, score below 55%, or completion below 55%.",
        f"**Grade-level focus:** Grade {int(weakest_grade.grade_level)} has the lowest average score ({weakest_grade.avg_score:.1f}%) in this generated sample.",
        f"**Course improvement opportunity:** {weakest_course.course_name} has the lowest course completion rate ({weakest_course.completion_rate:.1f}%) among the included courses.",
        f"**Engagement comparison:** High-engagement learners average {high_eng.average_score.mean():.1f}% versus {low_eng.average_score.mean():.1f}% for low-engagement learners."
    ]
    for item in findings:
        st.markdown(f"- {item}")
    st.warning("Interpretation: These are descriptive patterns in artificial data, not causal findings or validated student-risk predictions.")
    st.markdown("### Suggested administrator actions")
    st.markdown("""
- Review attendance support processes for learners below the chosen attendance threshold.
- Examine lesson structure and assessment alignment in courses with lower completion.
- Compare engagement patterns across activities before changing instructional design.
- Validate any intervention using real, appropriately governed institutional evaluation—not this synthetic demonstration.
""")
    st.plotly_chart(px.bar(grade_summary, x="grade_level", y="avg_score", title="Average score by grade",
                           labels={"grade_level":"Grade","avg_score":"Average score (%)"}), use_container_width=True)

def sql_challenges():
    st.subheader("SQL challenges: practice with synthetic education data")
    exercises = [
        {"title":"1. Learner count by grade","prompt":"Return each grade_level and the number of students in that grade. Sort by grade_level ascending.",
         "starter":"SELECT grade_level, COUNT(*) AS learner_count\nFROM students\nGROUP BY grade_level\nORDER BY grade_level;",
         "solution":"SELECT grade_level, COUNT(*) AS learner_count FROM students GROUP BY grade_level ORDER BY grade_level;",
         "hint":"Use GROUP BY with COUNT(*)."},
        {"title":"2. Average score by engagement","prompt":"Show engagement_status and average_score, rounded to one decimal, sorted from highest average score to lowest.",
         "starter":"SELECT engagement_status, ROUND(AVG(average_score), 1) AS avg_score\nFROM students\nGROUP BY engagement_status\nORDER BY avg_score DESC;",
         "solution":"SELECT engagement_status, ROUND(AVG(average_score), 1) AS avg_score FROM students GROUP BY engagement_status ORDER BY avg_score DESC;",
         "hint":"Aggregate with AVG(), then sort the alias in descending order."},
        {"title":"3. Learners needing review","prompt":"Count learners whose attendance is below 70 OR average_score is below 55 OR course_completion_rate is below 55.",
         "starter":"SELECT COUNT(*) AS learners_to_review\nFROM students\nWHERE attendance_rate < 70\n   OR average_score < 55\n   OR course_completion_rate < 55;",
         "solution":"SELECT COUNT(*) AS learners_to_review FROM students WHERE attendance_rate < 70 OR average_score < 55 OR course_completion_rate < 55;",
         "hint":"Use WHERE with OR conditions."},
        {"title":"4. Course completion ranking","prompt":"List course_name and completion_rate from highest to lowest.",
         "starter":"SELECT course_name, completion_rate\nFROM courses\nORDER BY completion_rate DESC;",
         "solution":"SELECT course_name, completion_rate FROM courses ORDER BY completion_rate DESC;",
         "hint":"Use ORDER BY completion_rate DESC."},
        {"title":"5. Activity volume by type","prompt":"Count engagement events for each activity_type and sort from most frequent to least frequent.",
         "starter":"SELECT activity_type, COUNT(*) AS event_count\nFROM engagement_events\nGROUP BY activity_type\nORDER BY event_count DESC;",
         "solution":"SELECT activity_type, COUNT(*) AS event_count FROM engagement_events GROUP BY activity_type ORDER BY event_count DESC;",
         "hint":"Group events by activity_type."},
        {"title":"6. Average activity duration","prompt":"For each activity_type, calculate average duration_minutes rounded to one decimal.",
         "starter":"SELECT activity_type, ROUND(AVG(duration_minutes), 1) AS avg_minutes\nFROM engagement_events\nGROUP BY activity_type;",
         "solution":"SELECT activity_type, ROUND(AVG(duration_minutes), 1) AS avg_minutes FROM engagement_events GROUP BY activity_type;",
         "hint":"Use AVG(duration_minutes) with GROUP BY."},
        {"title":"7. Join course events","prompt":"Show each course_id and number of events for that course. Include courses with zero events.",
         "starter":"SELECT c.course_id, c.course_name, COUNT(e.event_id) AS event_count\nFROM courses c\nLEFT JOIN engagement_events e ON c.course_id = e.course_id\nGROUP BY c.course_id, c.course_name\nORDER BY event_count DESC;",
         "solution":"SELECT c.course_id, c.course_name, COUNT(e.event_id) AS event_count FROM courses c LEFT JOIN engagement_events e ON c.course_id=e.course_id GROUP BY c.course_id,c.course_name ORDER BY event_count DESC;",
         "hint":"Use a LEFT JOIN from courses to engagement_events and count the event key."},
        {"title":"8. Grade and region comparison","prompt":"Calculate average attendance for each grade_level and region pair.",
         "starter":"SELECT grade_level, region, ROUND(AVG(attendance_rate), 1) AS avg_attendance\nFROM students\nGROUP BY grade_level, region\nORDER BY grade_level, region;",
         "solution":"SELECT grade_level, region, ROUND(AVG(attendance_rate), 1) AS avg_attendance FROM students GROUP BY grade_level,region ORDER BY grade_level,region;",
         "hint":"Group by both dimensions."},
        {"title":"9. Top 10 scores","prompt":"Return the 10 highest average_score values with student_id and grade_level.",
         "starter":"SELECT student_id, grade_level, average_score\nFROM students\nORDER BY average_score DESC\nLIMIT 10;",
         "solution":"SELECT student_id, grade_level, average_score FROM students ORDER BY average_score DESC LIMIT 10;",
         "hint":"Sort descending and use LIMIT 10."},
        {"title":"10. Completion bands","prompt":"Count students in three completion bands: High (80+), Medium (55 to under 80), Low (under 55).",
         "starter":"SELECT CASE WHEN course_completion_rate >= 80 THEN 'High'\n WHEN course_completion_rate >= 55 THEN 'Medium'\n ELSE 'Low' END AS completion_band,\n COUNT(*) AS learner_count\nFROM students\nGROUP BY completion_band;",
         "solution":"SELECT CASE WHEN course_completion_rate >= 80 THEN 'High' WHEN course_completion_rate >= 55 THEN 'Medium' ELSE 'Low' END AS completion_band, COUNT(*) AS learner_count FROM students GROUP BY completion_band;",
         "hint":"Use CASE WHEN to create a derived category."}
    ]
    labels=[x["title"] for x in exercises]
    choice=st.selectbox("Choose a challenge", labels)
    ex=next(x for x in exercises if x["title"]==choice)
    st.markdown(f"**Task:** {ex['prompt']}")
    with st.expander("Hint"):
        st.write(ex["hint"])
    query=st.text_area("Write your SQL query", value=ex["starter"], height=160, key="challenge_query")
    if st.button("Run challenge query", type="primary"):
        try:
            q=query.strip()
            if not (q.lower().startswith("select") or q.lower().startswith("with")):
                raise ValueError("Only SELECT/WITH queries are allowed.")
            if ";" in q.rstrip(";"):
                raise ValueError("Run one query at a time.")
            conn=make_sql_connection()
            result=pd.read_sql_query(q,conn)
            conn.close()
            st.success(f"Query executed successfully: {len(result)} rows returned.")
            st.dataframe(result,use_container_width=True,hide_index=True)
        except Exception as exc:
            st.error(f"Query error: {exc}")
    with st.expander("Show reference solution"):
        st.code(ex["solution"],language="sql")

def executive_reports():
    st.subheader("Executive reports")
    st.write("Generate a downloadable workbook containing synthetic source data and executive KPI summaries.")
    k1,k2,k3,k4=st.columns(4)
    k1.metric("Learners",f"{len(students):,}")
    k2.metric("Average score",f"{students.average_score.mean():.1f}%")
    k3.metric("Attendance",f"{students.attendance_rate.mean():.1f}%")
    k4.metric("At-risk review flag",f"{(students.support_flag=='At Risk').mean()*100:.1f}%")
    st.markdown("### Report contents")
    st.markdown("- Executive KPIs\n- Student-level synthetic records\n- Course summary\n- LMS engagement event detail")
    st.download_button("📥 Download Executive Report (Excel)", data=build_executive_report(),
                       file_name="k12_learning_analytics_executive_report.xlsx",
                       mime="application/vnd.openxmlformats-officedocument.spreadsheetml.sheet",
                       type="primary")
    summary = pd.DataFrame({
        "Metric":["Learners","Average score (%)","Average attendance (%)","Average completion (%)","At-risk review indicator (%)"],
        "Value":[len(students),round(students.average_score.mean(),1),round(students.attendance_rate.mean(),1),
                 round(students.course_completion_rate.mean(),1),round((students.support_flag=="At Risk").mean()*100,1)]
    })
    st.download_button("📥 Download KPI Summary (CSV)",summary.to_csv(index=False),
                       "k12_executive_kpi_summary.csv","text/csv")
    st.caption("The downloadable report contains generated demonstration records only.")

with st.sidebar:
    pass

if page == "Executive Overview":
    st.subheader("Executive overview")
    c1,c2,c3,c4=st.columns(4)
    c1.metric("Students",f"{len(students):,}")
    c2.metric("Average score",f"{students.average_score.mean():.1f}%")
    c3.metric("Average attendance",f"{students.attendance_rate.mean():.1f}%")
    c4.metric("Course completion",f"{students.course_completion_rate.mean():.1f}%")
    left,right=st.columns(2)
    with left:
        by_grade=students.groupby("grade_level",as_index=False).average_score.mean()
        st.plotly_chart(px.bar(by_grade,x="grade_level",y="average_score",title="Average score by grade",
                               labels={"grade_level":"Grade","average_score":"Average score (%)"}),use_container_width=True)
    with right:
        risk=students.support_flag.value_counts().rename_axis("status").reset_index(name="learners")
        st.plotly_chart(px.pie(risk,names="status",values="learners",title="Learner support review indicator"),use_container_width=True)
    st.caption("All values describe generated demonstration records; they are not real school outcomes.")

elif page == "Business Insights":
    business_insights()

elif page == "Student Performance":
    st.subheader("Student performance analysis")
    grade=st.multiselect("Grade level",sorted(students.grade_level.unique()),default=sorted(students.grade_level.unique()))
    region_filter=st.multiselect("Region",sorted(students.region.unique()),default=sorted(students.region.unique()))
    df=students[students.grade_level.isin(grade)&students.region.isin(region_filter)]
    a,b,c=st.columns(3)
    a.metric("Learners in selection",len(df))
    b.metric("Average score",f"{df.average_score.mean():.1f}%" if len(df) else "—")
    c.metric("Average attendance",f"{df.attendance_rate.mean():.1f}%" if len(df) else "—")
    if len(df):
        st.plotly_chart(px.scatter(df,x="attendance_rate",y="average_score",color="engagement_status",
                                   hover_data=["grade_level","region"],title="Attendance vs. average score"),use_container_width=True)
        st.plotly_chart(px.box(df,x="grade_level",y="average_score",title="Score distribution by grade"),use_container_width=True)
        st.dataframe(df,use_container_width=True,hide_index=True)
    else:
        st.warning("No rows match the selected filters.")

elif page == "Course Analytics":
    st.subheader("Course analytics")
    st.dataframe(courses,use_container_width=True,hide_index=True)
    st.plotly_chart(px.bar(courses,x="course_name",y="completion_rate",color="category",title="Course completion rate",
                           labels={"completion_rate":"Completion (%)","course_name":"Course"}),use_container_width=True)
    st.plotly_chart(px.scatter(courses,x="average_score",y="completion_rate",size="enrolled_students",
                               color="category",hover_name="course_name",title="Course score vs. completion"),use_container_width=True)

elif page == "Engagement Analytics":
    st.subheader("Learning engagement analytics")
    event_counts=events.groupby("activity_type",as_index=False).agg(events=("event_id","count"),avg_duration=("duration_minutes","mean"))
    left,right=st.columns(2)
    with left:
        st.plotly_chart(px.bar(event_counts,x="activity_type",y="events",title="Activity events by type"),use_container_width=True)
    with right:
        st.plotly_chart(px.bar(event_counts,x="activity_type",y="avg_duration",title="Average activity duration (minutes)"),use_container_width=True)
    daily=events.groupby(events.event_date.dt.to_period("W").astype(str)).size().reset_index(name="events")
    st.plotly_chart(px.line(daily,x="event_date",y="events",markers=True,title="Weekly learning activity"),use_container_width=True)

elif page == "SQL Playground":
    st.subheader("SQL playground")
    st.write("Run read-only SQL queries against synthetic tables: students, courses and engagement_events.")
    default="""SELECT grade_level, ROUND(AVG(average_score), 1) AS avg_score,
       COUNT(*) AS learner_count
FROM students GROUP BY grade_level ORDER BY grade_level;"""
    query=st.text_area("SQL query",value=default,height=170)
    if st.button("▶ Run query",type="primary"):
        try:
            q=query.strip()
            if not (q.lower().startswith("select") or q.lower().startswith("with")):
                raise ValueError("Only SELECT/WITH queries are permitted.")
            if ";" in q.rstrip(";"):
                raise ValueError("Please run one statement at a time.")
            conn=make_sql_connection()
            result=pd.read_sql_query(q,conn)
            conn.close()
            st.success(f"Query returned {len(result)} rows.")
            st.dataframe(result,use_container_width=True,hide_index=True)
            st.download_button("Download result CSV",result.to_csv(index=False),"sql_result.csv","text/csv")
        except Exception as exc:
            st.error(f"Query could not be run: {exc}")

elif page == "SQL Challenges":
    sql_challenges()

elif page == "Executive Reports":
    executive_reports()

elif page == "Data Explorer":
    st.subheader("Synthetic data explorer")
    table=st.selectbox("Choose table",["students","courses","engagement_events"])
    frame={"students":students,"courses":courses,"engagement_events":events}[table]
    st.write(f"Rows: {len(frame):,} | Columns: {len(frame.columns)}")
    st.dataframe(frame,use_container_width=True,hide_index=True)
    st.download_button(f"Download {table}.csv",frame.to_csv(index=False),f"{table}.csv","text/csv")

st.divider()
st.caption("Portfolio demonstration • Synthetic data only • Python • SQL • Streamlit • Pandas • Plotly")
