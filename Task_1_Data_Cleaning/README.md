# Netflix Data Cleaning and Preprocessing

## Project Overview
This project focuses on cleaning and preprocessing the Netflix Movies and TV Shows dataset using Python and Pandas.

## Dataset Information
- Total Records: 8,807
- Total Columns: 12
- Dataset Format: CSV

## Technologies Used
- Python
- Pandas
- NumPy
- VS Code

## Data Cleaning Steps
1. Imported the Netflix dataset using Pandas.
2. Checked dataset structure and information.
3. Identified missing values.
4. Checked duplicate records.
5. Handled missing values in director, cast, country, rating, and duration columns.
6. Converted the date_added column into datetime format.
7. Corrected inconsistent values in rating and duration columns.
8. Exported the cleaned dataset into a CSV file.

## Final Results
- Total Records: 8,807
- Total Columns: 12
- Duplicate Records: 0
- Original missing dates retained: 10
- Cleaned dataset successfully saved.

## Project Structure
```text
Netflix_Data_Cleaning/
├── dataset/
│   └── netflix_titles.csv
├── notebooks/
├── output/
│   └── cleaned_netflix_data.csv
├── screenshots/
├── src/
│   └── data_cleaning.py
├── README.md
└── requirements.txt
```

## How to Run

Install the required libraries:

```bash
py -m pip install pandas numpy
```

Run the project:

```bash
py src/data_cleaning.py
```

## Output
The cleaned dataset is saved at:

`output/cleaned_netflix_data.csv`

## Conclusion
This project demonstrates data cleaning and preprocessing techniques using Python and Pandas. The cleaned dataset can be used for further data analysis.