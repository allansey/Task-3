# Data Analyst Internship - Task 3: Dashboard Design

This repository contains the deliverables for Task 3: Dashboard Design, an interactive dashboard for business stakeholders using a synthetic fraud dataset.

## Contents
1. **`dashboard.py`**: A complete, interactive dashboard built using Streamlit in Python. It provides insights into transactions, volumes, and fraud cases.
2. **`interview_questions.md`**: Answers to the seven interview questions related to dashboard design and data analysis.
3. **`synthetic_fraud_dataset.csv`**: The dataset used to power the dashboard (originally provided in the task environment).

## Dashboard Features
The interactive dashboard (`dashboard.py`) incorporates the requested features:
- **KPIs**: Summary cards displaying Total Transactions, Total Volume, Fraudulent Transactions, and Fraud Rate.
- **Slicers/Filters**: A sidebar with multi-select filters for Country, Transaction Type, and Merchant Category.
- **Time-Series Analysis**: A line chart analyzing total transaction volume by the hour of the day.
- **Visualizations**: 
  - Fraud Cases per Merchant Category (Bar chart)
  - Transaction Volume by Type (Pie chart)
  - Device vs. IP Risk Score Analysis (Scatter plot)
- **Consistent Color Theme**: Styled with a cohesive layout using Streamlit's interface and Plotly.
- **Navigation/Structure**: Organized cleanly with KPIs at the top followed by charts, and a data table for raw record browsing at the bottom.

## How to Run the Dashboard
If you want to view the dashboard locally, follow these steps:

1. Ensure you have Python installed.
2. Install the required libraries:
   ```bash
   pip install streamlit pandas plotly
   ```
3. Run the dashboard application:
   ```bash
   streamlit run dashboard.py
   ```
4. The dashboard will open automatically in your default web browser.

## Outcome
Through this task, an interactive and analytical dashboard was built demonstrating proficiency in selecting the right KPIs, building effective charts (bar, line, pie, scatter), adding interactivity via slicers, and maintaining a professional layout for business stakeholders.
