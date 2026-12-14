# K12 Learning Analytics Playground
## Project Case Study

**Portfolio project | Python · SQL · Pandas · Streamlit · Plotly · SQLite**

**Live application:** https://k12-learning-analytics-playground-hnjwnemtka4u9djvh8zwl5.streamlit.app  
**Source code:** https://github.com/apap8085/K12-Learning-Analytics-Playground

---

## 1. Project overview

The K12 Learning Analytics Playground is an interactive portfolio application that demonstrates how educational data can be explored, analyzed, and communicated to school administrators.

The application uses **synthetic educational data only**. It provides student-performance analysis, course-completion reporting, LMS engagement analysis, a read-only SQL practice environment, guided SQL challenges, business-oriented findings, and downloadable executive reports.

The project is intended for learning and portfolio demonstration. It is not connected to a real school or learning management system, and its findings should not be interpreted as actual institutional outcomes.

## 2. Business problem

School and learning-program administrators may need to understand questions such as:

- How do average scores and attendance vary across grade levels?
- Which courses have comparatively higher or lower completion rates?
- What types of learning activities appear in the LMS event data?
- Which synthetic learner records meet defined thresholds for further review?
- How can analytical results be summarized for non-technical stakeholders?

This project creates a safe demonstration environment in which these questions can be explored without using real student records.

## 3. Objectives

1. Build an interactive analytics application using Python.
2. Create and analyze synthetic K12 and LMS-style datasets.
3. Demonstrate SQL aggregation, filtering, sorting, and joins.
4. Translate descriptive results into clearly qualified business observations.
5. Generate downloadable executive reporting outputs.
6. Publish the application and source code as a portfolio project.

## 4. Data overview

The enhanced project includes three synthetic CSV datasets.

| Dataset | Records | Purpose |
|---|---:|---|
| `students.csv` | 1,200 | Learner-level grade, region, attendance, score, study-hours, completion, engagement and review-flag fields |
| `courses.csv` | 6 | Course enrolment, completion, completion rate, average score and instructor-rating fields |
| `engagement_events.csv` | 3,200 | Activity events with learner/course identifiers, event date, activity type and duration |

### Important data note

All records are generated sample data. They are not copied from a school, district, LMS provider, or actual student population. The project should not be used to make decisions about real learners.

## 5. Technology stack

| Technology | Role in the project |
|---|---|
| Python | Application and analysis logic |
| Pandas | Data loading, transformation and aggregation |
| Streamlit | Interactive web application |
| Plotly | Interactive charts |
| SQLite | In-memory SQL practice tables |
| GitHub | Source-code repository and version history |
| Streamlit Community Cloud | Public portfolio deployment |
| OpenPyXL | Excel workbook generation through Pandas |

The application loads the included CSV files. For SQL practice, it creates in-memory SQLite tables from the synthetic data. The SQL interface is intended as a learning feature, not as a hardened multi-user database service.

## 6. Application modules

### 6.1 Executive Overview
Presents high-level learner, average-score, attendance and course-completion metrics, along with grade-level and learner-review visualizations.

### 6.2 Business Insights
Displays descriptive findings for school-administrator scenarios, including:
- Learners meeting the project's review rule.
- Learners with attendance below the configured threshold.
- Learners with course completion below the configured threshold.
- Grade-level average-score comparisons.
- Course completion comparisons.
- Average scores by engagement category.

The page also presents possible areas for investigation. These are prompts for further analysis, not proven interventions.

### 6.3 Student Performance
Allows users to filter the synthetic learner data by grade and region, then inspect selected learner records and compare attendance and average scores.

### 6.4 Course Analytics
Shows course-level completion, average scores, enrolment and related comparisons.

### 6.5 Engagement Analytics
Summarizes LMS-style activity counts, average activity duration and activity trends over time.

### 6.6 SQL Playground
Provides a read-only SQL practice area using the `students`, `courses`, and `engagement_events` tables. Query results can be inspected and downloaded as CSV.

### 6.7 SQL Challenges
Provides ten guided exercises covering:
- `COUNT`, `AVG`, and `GROUP BY`
- `WHERE` conditions
- `ORDER BY` and `LIMIT`
- `LEFT JOIN`
- `CASE WHEN`
- Grouping by multiple dimensions

Each exercise includes a task, hint and reference solution.

### 6.8 Executive Reports
Generates an Excel workbook containing:
- Executive KPIs
- Student Summary
- Course Summary
- Engagement Events

A separate KPI summary can also be downloaded as CSV.

### 6.9 Data Explorer
Allows users to inspect and download the synthetic source tables.

## 7. Selected findings from the synthetic dataset

The following values were calculated from the included enhanced-version CSV files.

| Measure | Result |
|---|---:|
| Synthetic learners | 1,200 |
| Average learner score | 76.7% |
| Average attendance | 85.2% |
| Average course-completion measure in the learner table | 74.0% |
| Learners meeting the review rule | 198 (16.5%) |
| Learners with attendance below 70% | 80 |
| Learners with completion below 55% | 127 |

### Grade-level observation
Grade 8 has the lowest average score in this generated learner dataset, at approximately 76.0%. This is a descriptive comparison and does not explain why the difference occurs.

### Course-completion observation
Computer Science has the highest course completion rate in the course summary (94.7%), while History has the lowest (66.2%). The difference is 28.5 percentage points.

### Engagement observation
Average learner scores by engagement category are approximately:
- High: 80.8%
- Medium: 76.5%
- Low: 71.2%

This is an association in synthetic data. It does not establish that engagement causes higher scores.

### Activity-volume observation
The event dataset contains 3,200 events across five activity types:
- Discussion: 655
- Video View: 654
- Assignment Submission: 649
- Quiz Attempt: 625
- Resource Download: 617

Resource Download has the highest average recorded event duration in the synthetic event table (19.6 minutes). Event duration should not automatically be interpreted as active learning time.

## 8. Example SQL analysis

### Course completion ranking

```sql
SELECT
    course_name,
    enrolled_students,
    completed_students,
    completion_rate
FROM courses
ORDER BY completion_rate DESC;
```

This query sorts the six course records from highest to lowest completion rate.

### Learner review-rule count

```sql
SELECT COUNT(*) AS learners_to_review
FROM students
WHERE attendance_rate < 70
   OR average_score < 55
   OR course_completion_rate < 55;
```

This query counts learner records that meet at least one of the demonstration thresholds.

### Activity volume by type

```sql
SELECT
    activity_type,
    COUNT(*) AS event_count
FROM engagement_events
GROUP BY activity_type
ORDER BY event_count DESC;
```

This query summarizes the number of LMS-style events by activity type.

## 9. Business interpretation and possible follow-up questions

The synthetic results can be used to demonstrate how an analyst moves from a metric to a question for further investigation.

| Observation | Possible follow-up analysis |
|---|---|
| Grade 8 has the lowest average score | Compare score distributions, attendance and engagement within Grade 8 |
| History has the lowest course completion | Examine course design, assessment structure and activity patterns |
| Scores differ across engagement categories | Explore whether the pattern remains after segmenting by grade or other available fields |
| Some learners meet the review thresholds | Inspect the contributing indicators separately rather than treating the flag as a diagnosis |

The project does not establish causal explanations or recommend interventions for real students.

## 10. Testing and validation performed

Manual checks reported during project walkthrough included:

- Application deployed and opened on Streamlit Community Cloud.
- Executive Overview and navigation modules loaded.
- Business Insights KPI values matched the synthetic source data: 198 review-flagged learners (16.5%), 80 with attendance below 70%, and 127 with completion below 55%.
- Business Insights comparisons were checked against source data, including Grade 8, History, and engagement-category averages.
- SQL Challenge 4 returned six courses in descending completion-rate order, matching the source course table.
- SQL Challenge 5 returned five activity types and a total of 3,200 events, matching the source event table.
- SQL challenges 1 and 7 were also reported as executed successfully.
- Executive Excel report download was tested.
- Student grade/region filters and CSV download were tested.

These are manual portfolio checks, not a claim of exhaustive automated test coverage. Additional regression tests should be run when the application or datasets change.

## 11. Limitations

- The data is synthetic and may not reflect real educational populations or LMS usage.
- The learner review flag is a simple rule-based indicator using thresholds; it is not a predictive model or validated risk assessment.
- Engagement and score comparisons are descriptive and do not demonstrate causation.
- The course summary and learner-level course-completion measure are separate synthetic data views; they should not be assumed to reconcile as a real institutional data model.
- The SQL playground is intended for practice and is not designed as a secure public database service.
- The application does not authenticate school users, connect to institutional systems, or store real student data.

## 12. Privacy-conscious design

The public demonstration uses generated data bundled with the application. It does not require real student records or institutional LMS access. Users should not upload real student or personally identifiable information to the demonstration.

This approach reduces the need to handle sensitive educational records for the portfolio use case. It does not mean that hosting, website access logs, or account/payment services are free of all privacy obligations.

## 13. Future enhancements

Potential future improvements include:
- Add a formal data dictionary and KPI glossary.
- Add automated data-quality checks for schema, nulls, duplicates and value ranges.
- Add downloadable PDF executive summaries.
- Add more SQL exercises and answer validation.
- Improve accessibility and mobile layout.
- Add documented reproducible test cases and screenshots.
- Add a separate case-study walkthrough for interview demonstrations.

## 14. Resume-ready project description

**K12 Learning Analytics & Student Performance Dashboard | Python, SQL, Pandas, Streamlit, Plotly, SQLite**

- Developed an interactive analytics application using synthetic K12 learner, course and LMS engagement datasets.
- Used Python and Pandas to explore learner performance, attendance, course completion and engagement patterns.
- Created SQL analyses using aggregation, filtering, sorting, conditional logic and joins.
- Built interactive dashboards and business-oriented summaries to communicate descriptive educational trends.
- Developed guided SQL challenges and a read-only SQL practice environment.
- Generated downloadable Excel executive reports and CSV summaries.
- Published the application through Streamlit Community Cloud and maintained the source code in GitHub.

**Before using these bullets:** The candidate should personally review the code, understand the SQL and calculations, and be prepared to explain the design decisions and limitations.

---

## Links

- **Live application:** https://k12-learning-analytics-playground-hnjwnemtka4u9djvh8zwl5.streamlit.app
- **GitHub repository:** https://github.com/apap8085/K12-Learning-Analytics-Playground
