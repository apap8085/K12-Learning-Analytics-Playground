# K12 Learning Analytics Playground — Enhanced Edition

A portfolio application demonstrating educational data analysis using **synthetic data only**.

## Project Links

- [Live Application](https://k12-learning-analytics-playground-hnjwnemtka4u9djvh8zwl5.streamlit.app)
- [Detailed Project Case Study](docs/K12_Learning_Analytics_Case_Study.md)
- [Source Code](https://github.com/apap8085/K12-Learning-Analytics-Playground)
- 
## New enhancements
1. **Business Insights:** descriptive findings and suggested administrator actions.
2. **SQL Challenges:** 10 practical SQL tasks with hints, query execution and reference solutions.
3. **Executive Reports:** downloadable Excel workbook with KPI, student, course and engagement sheets; plus KPI CSV.

## Existing modules
Executive Overview, Student Performance, Course Analytics, Engagement Analytics, SQL Playground and Data Explorer.

## Run locally (Windows)
```powershell
python -m venv venv
venv\\Scripts\\activate
pip install -r requirements.txt
streamlit run app.py
```

## Deploy/update on Streamlit Community Cloud
The app is deployed from GitHub. Replace the repository contents with this enhanced version, keeping the same repository and `main` branch. Streamlit Community Cloud will detect the commit and redeploy automatically.

Main file: `app.py`

## Dataset
- `data/students.csv`: 1,200 synthetic learners
- `data/courses.csv`: 6 synthetic courses
- `data/engagement_events.csv`: 3,200 synthetic LMS events

## Privacy and interpretation
All records are generated for demonstration. Do not upload real student records. The support flag is a simple illustrative rule, not a validated prediction or diagnosis. Findings are descriptive and do not establish causation.

## Resume project description
**K12 Learning Analytics & Student Performance Dashboard | Python, SQL, Pandas, Streamlit, Plotly**
- Developed an interactive analytics application using synthetic K12 student and LMS datasets.
- Performed SQL analysis of student performance, attendance, course completion and engagement.
- Created business-oriented insights and descriptive recommendations for academic administrators.
- Built 10 SQL practice challenges and an interactive query playground.
- Automated downloadable executive reporting with KPI summaries and Excel exports.
- Used synthetic data to demonstrate privacy-conscious analytics without processing real student records.

Only include skills and results that you have personally tested and can explain in an interview.
