# K12 Learning Analytics Playground

A portfolio-ready interactive analytics application using **100% synthetic educational data**. Built with Python, Streamlit, Pandas, Plotly and SQLite.

## Features

- Executive KPI dashboard
- Student performance analysis with filters
- Course completion analytics
- LMS engagement and activity analysis
- Read-only SQL playground with sample exercises
- Synthetic source-data explorer and CSV downloads
- No customer uploads, student accounts, or real student records

## Quick start (Windows)

1. Install Python 3.10 or newer.
2. Extract this project folder.
3. Open Command Prompt or PowerShell in the project folder.
4. Create and activate a virtual environment:

```powershell
py -m venv .venv
.venv\Scripts\activate
```

5. Install dependencies:

```powershell
pip install -r requirements.txt
```

6. Run:

```powershell
streamlit run app.py
```

The app opens at `http://localhost:8501`.

## Deploy free using Streamlit Community Cloud

1. Create a GitHub repository and upload all project files.
2. Sign in to Streamlit Community Cloud using GitHub.
3. Select **Create app**, choose the repository and branch.
4. Set the main file path to `app.py`.
5. Deploy.

Keep `app.py`, `requirements.txt`, and the `data/` directory in the repository. Check the hosting provider's current free-tier terms before publishing.

## Data dictionary

### `data/students.csv`
- `student_id`: synthetic learner identifier
- `grade_level`: grade 6–12
- `region`: synthetic broad region
- `enrollment_date`: synthetic enrolment date
- `attendance_rate`: percentage
- `average_score`: assessment score percentage
- `study_hours_per_week`: estimated weekly study hours
- `course_completion_rate`: percentage
- `engagement_status`: High / Medium / Low
- `support_flag`: illustrative At Risk / On Track indicator

### `data/courses.csv`
Course-level synthetic enrolment, completion, score and instructor-rating summary.

### `data/engagement_events.csv`
Synthetic event-level activity records such as video views, quiz attempts and resource downloads.

## Example SQL

```sql
SELECT
    engagement_status,
    COUNT(*) AS learner_count,
    ROUND(AVG(average_score), 1) AS average_score
FROM students
GROUP BY engagement_status
ORDER BY average_score DESC;
```

## Portfolio description

**K12 Learning Analytics & Student Performance Dashboard | Python, SQL, Pandas, Streamlit, Plotly**

- Developed an interactive analytics application using synthetic K12 student and LMS datasets.
- Performed SQL-based analysis of student performance, attendance, course completion and engagement.
- Used Python and Pandas for data preparation and exploratory analysis.
- Designed interactive dashboards and KPI visualizations to communicate educational trends.
- Built a read-only SQL playground and downloadable dataset exploration features.
- Used synthetic data to demonstrate a privacy-conscious analytics workflow without processing real student records.

Only claim features and results that you have personally run, tested and can explain in an interview.

## Important notes

- All data is generated for demonstration and is not representative of a real school.
- `support_flag` is a simple illustrative rule-based indicator, not a validated prediction or diagnosis.
- Do not upload real student data to this public demo.
- The SQL playground accepts read-only SELECT/WITH queries. It is a learning feature, not a hardened multi-user database service.
- Review dependency licences and hosting terms before commercial use.
