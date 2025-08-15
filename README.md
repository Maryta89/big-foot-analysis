Title: Bigfoot Sightings Data Analysis 🦶📊

Description:
This project analyzes reported Bigfoot sightings using a publicly available dataset. The analysis includes data cleaning, basic statistical summaries, and visualization to uncover interesting patterns over time, by location, and by other factors.

Steps:

Data Cleaning

Removed duplicate records.

Filtered out unrealistic years (before 1900 or after 2025).

Removed rows with missing Month values.

Standardized text formats for State and Season columns.

Basic Analysis

Number of reports by year.

Top 10 states with the most reports.

Reports by classification.

Reports distribution by season.

Visualization

Line chart for reports by year.

Bar chart for top states.

Bar chart for reports by class.

Pie chart for seasonal distribution.

Technologies Used:

Python 🐍

Pandas

Matplotlib

How to Run:

pip install pandas matplotlib
python bigfoot_analysis.py
