# Netflix Data Analysis Project

## Project Overview

This project focuses on analyzing Netflix Movies and TV Shows data using Python. It covers four major stages: Data Cleaning, Exploratory Data Analysis (EDA), Recommendation System Development, and Trend Prediction Analysis.

## Tasks Completed

### Task 1: Data Cleaning and Preprocessing

- Handled missing values.
- Checked duplicate records.
- Corrected inconsistent data.
- Converted date columns into datetime format.
- Exported the cleaned dataset.

### Task 2: Exploratory Data Analysis (EDA)

- Analyzed Movies vs TV Shows.
- Explored release-year trends.
- Analyzed country-wise content distribution.
- Identified popular genres and ratings.
- Analyzed movie durations and TV Show seasons.
- Visualized Netflix content added by year.

### Task 3: Netflix Recommendation System

- Developed a Content-Based Recommendation System.
- Prepared the cleaned Netflix dataset.
- Handled duplicate records using title, type, and release year.
- Combined content features such as type, genres, and descriptions.
- Applied TF-IDF Vectorization.
- Used Cosine Similarity to find similar titles.
- Generated top 5 recommendations for selected movies and TV shows.
- Improved recommendation relevance by giving additional importance to genres.

#### Sample Recommendation Results

**Input: Stranger Things**

| Recommended Title | Similarity Score |
|---|---:|
| Nightflyers | 66.81 |
| Helix | 66.30 |
| Chilling Adventures of Sabrina | 63.33 |
| The OA | 55.44 |
| The Messengers | 55.23 |

**Input: The Umbrella Academy**

| Recommended Title | Similarity Score |
|---|---:|
| Warrior Nun | 63.99 |
| The Messengers | 56.12 |
| The OA | 55.58 |
| The 4400 | 55.53 |
| DC's Legends of Tomorrow | 53.81 |

*Note: Similarity scores represent content similarity, not recommendation accuracy.*

### Task 4: Trend Prediction Analysis

- Prepared historical release-year data.
- Analyzed yearly Netflix content trends.
- Created visualizations of historical content releases.
- Built Linear Regression forecasting models.
- Compared two forecasting models.
- Evaluated model performance using Mean Absolute Error (MAE).
- Generated future content estimates for 2022–2026.
- Visualized historical trends and future predictions.
- Interpreted forecasting results and limitations.

#### Model Evaluation

Two Linear Regression models were trained and compared using the same testing period (2017–2021).

| Model | Training Period | MAE |
|---|---|---:|
| Model 1 | 2000–2016 | 380.04 |
| Model 2 | 2010–2016 | 255.14 |

Model 2 achieved a 32.86% lower MAE compared to Model 1.

#### Future Content Predictions

The final model was trained using historical data from 2010–2021.

| Year | Predicted Titles |
|---|---:|
| 2022 | 1,157 |
| 2023 | 1,239 |
| 2024 | 1,322 |
| 2025 | 1,404 |
| 2026 | 1,486 |

The model estimated a 28.44% increase in content between 2022 and 2026.

*Note: These values are model-generated estimates, not actual Netflix release figures.*

## Technologies Used

- Python
- Pandas
- NumPy
- Matplotlib
- Seaborn
- Scikit-learn
- Jupyter Notebook
- TF-IDF Vectorization
- Cosine Similarity
- Linear Regression
- Mean Absolute Error (MAE)

## Project Structure

```text
Netflix_Project/
│
├── screenshots/
│   ├── 01_Dataset_Processing.png
│   ├── 02_Stranger_Things_Recommendations.png
│   ├── 03_Umbrella_Academy_Recommendations.png
│   ├── 04_Task4_Historical_Trend.png
│   ├── 05_Task4_Actual_vs_Predicted.png
│   ├── 06_Task4_Model_Comparison.png
│   └── 07_Task4_Future_Trend.png
│
├── Task_1_Data_Cleaning/
│
├── Task_2_EDA/
│
├── Task_3_Recommendation_System/
│   └── Netflix_Recommendation_System.ipynb
│
├── Task_4_Trend_Prediction_Analysis/
│   └── Netflix_Trend_Prediction.ipynb
│
└── README.md
```

## Dataset

The project uses the Netflix Movies and TV Shows dataset containing 8,807 records and 12 columns.

The cleaned dataset was reused in the recommendation system and trend prediction analysis.

For Task 3:
- Original records: 8,807
- Duplicate records removed: 4
- Records after cleaning: 8,803

For Task 4:
- Original dataset records: 8,807
- Available release years: 74
- Historical analysis focused on release-year content counts.
- Latest release year available in the dataset: 2021.

## Key Findings

- Total titles: 8,807
- Movies: 6,131
- TV Shows: 2,676
- Average movie duration: 99.56 minutes
- Average TV Show seasons: 1.76
- Top content-producing country: United States
- India ranks second in content production.
- The highest yearly release count in the dataset was recorded in 2018, with 1,147 titles.

## Recommendation System Methodology

### TF-IDF Vectorization

TF-IDF converts textual information into numerical features so that the system can compare Netflix titles.

### Cosine Similarity

Cosine Similarity measures the similarity between titles based on their numerical feature vectors.

The recommendation model gives additional importance to genres to improve recommendation relevance.

## Trend Prediction Methodology

### Historical Trend Analysis

Yearly content counts were prepared using the release-year column to understand historical trends.

### Linear Regression

Linear Regression was used to identify historical patterns and estimate future content counts.

### Model Evaluation

Mean Absolute Error (MAE) was used to compare the prediction performance of the two models on the same testing period.

## Limitations

- Recommendations are based on available content features.
- User viewing history and personal preferences are not considered.
- Similarity scores do not represent recommendation accuracy.
- Trend predictions depend on historical release-year patterns.
- The dataset contains release-year information only up to 2021, so future predictions are estimates rather than actual Netflix data.
- Linear Regression may not capture sudden changes in content release patterns.

## Conclusion

This project demonstrates a practical Data Science workflow using Python, starting from data cleaning and exploratory analysis to building recommendation and forecasting models.

It provides hands-on experience in data preprocessing, data visualization, feature engineering, text vectorization, similarity analysis, predictive modeling, and model evaluation.

## Author

**Akash Chaware**