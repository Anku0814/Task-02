# DATA ANALYTICS INTERNSHIP – TASK 02 (Full Package)

This repository contains a full Exploratory Data Analysis performed on `Salary_Dataset.csv`.

## What I produced
- `/data/salary_dataset_cleaned.csv` - cleaned dataset
- `/notebooks/EDA_Task02_Full.ipynb` - Jupyter notebook with EDA steps
- `/scripts/clean_and_eda.py` - reusable script
- `/screenshots/` - PNG charts generated during EDA
- `/reports/Task02_EDA_Report.pdf` - PDF report combining text and figures

## How to run
1. Clone repository or extract files.
2. (Optional) Install dependencies: pandas, matplotlib, numpy.
3. Open the notebook: `notebooks/EDA_Task02_Full.ipynb` and run cells.
4. Or run the script: `python scripts/clean_and_eda.py`

## Notes
- Numeric columns detected: ['employee_id', 'age', 'experience_years', 'salary_usd', 'bonus_usd', 'work_hours_per_week', 'performance_score', 'joining_year']
- Categorical columns detected: ['name', 'gender', 'country', 'city', 'education', 'job_title', 'department', 'remote_work', 'contract_type']
- Rows: 1200, Columns: 17
- Missing values total: 0
- Duplicate rows: 0

Screenshots are saved in `/screenshots/`. The PDF report is in `/reports/Task02_EDA_Report.pdf`.
