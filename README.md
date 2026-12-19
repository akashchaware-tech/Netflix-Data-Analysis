# Netflix Data Analysis Project

## Project Overview

This project focuses on analyzing Netflix Movies and TV Shows data using Python. It covers six major stages: Data Cleaning, Exploratory Data Analysis (EDA), Recommendation System Development, Trend Prediction Analysis, Machine Learning Classification, and Business Insights Dashboard Development.

## Live Dashboard

**[Open Netflix Business Insights Dashboard](https://netflix-data-analysis-bmzh7devfuppl33f3ari8n.streamlit.app/)**

Explore Netflix content trends, country-wise distribution, genres, ratings, movie duration predictions, and business insights through an interactive Streamlit dashboard.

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

| Model | Training Period | MAE |
|---|---|---:|
| Model 1 | 2000–2016 | 380.04 |
| Model 2 | 2010–2016 | 255.14 |

Model 2 achieved a 32.86% lower MAE than Model 1 on the same testing period.

#### Future Content Predictions

| Year | Predicted Titles |
|---|---:|
| 2022 | 1,157 |
| 2023 | 1,239 |
| 2024 | 1,322 |
| 2025 | 1,404 |
| 2026 | 1,486 |

The model estimated a 28.44% increase between 2022 and 2026.

*Note: These values are model-generated estimates, not actual Netflix release figures.*

### Task 5: Machine Learning Classification Model

- Prepared Netflix data for classification.
- Selected release year, rating, and country as model features.
- Converted categorical values into numerical values using One-Hot Encoding.
- Split the dataset into 80% training data and 20% testing data.
- Developed Decision Tree and Random Forest classification models.
- Identified and removed the genre feature to avoid feature leakage.
- Evaluated models using Accuracy, Precision, Recall, and F1-score.
- Compared both classification models using a confusion matrix.

#### Feature Leakage Check

Initially, the `listed_in` (genre) column was included in model training.

Further analysis showed:
- 2,571 TV Shows contained the word "TV" in their genre labels.
- No Movies contained this label.

The genre feature was removed to prevent the model from using this shortcut.

#### Revised Model Performance

| Classification Model | Accuracy |
|---|---:|
| Decision Tree | 75.54% |
| Random Forest | 76.11% |

Random Forest achieved the higher accuracy of 76.11%.

#### Random Forest Classification Results

| Metric | Movie | TV Show |
|---|---:|---:|
| Precision | 0.81 | 0.62 |
| Recall | 0.86 | 0.54 |
| F1-score | 0.83 | 0.58 |

#### Confusion Matrix Results

| Actual vs Predicted | Predicted Movie | Predicted TV Show |
|---|---:|---:|
| Actual Movie | 1,052 | 175 |
| Actual TV Show | 246 | 289 |

*Note: The classification model performs better at identifying Movies than TV Shows.*

### Task 6: Business Insights Dashboard

Developed an interactive Netflix Business Insights Dashboard using Streamlit and Python.

#### Dashboard Features

- Interactive dashboard with content-type filters.
- KPI cards showing total titles, Movies, TV Shows, and countries.
- Content trends visualization.
- Movie vs TV Show distribution.
- Top 10 countries analysis.
- Top 10 genres analysis.
- Content ratings distribution.
- Movie duration prediction using a trained Machine Learning regression model.
- Business insights and recommendations based on dataset analysis.

#### Movie Duration Prediction

Developed a regression model to estimate movie duration using selected input features.

| Evaluation Metric | Result |
|---|---:|
| Mean Absolute Error (MAE) | 15.95 minutes |
| R² Score | 0.34 |

The model provides estimated movie durations based on selected inputs. Its predictive performance is moderate and should be interpreted with this limitation in mind.

#### Live Deployment

The dashboard is deployed using Streamlit Community Cloud.

**[Launch Live Dashboard](https://netflix-data-analysis-bmzh7devfuppl33f3ari8n.streamlit.app/)**

## Technologies Used

- Python
- Pandas
- NumPy
- Matplotlib
- Seaborn
- Scikit-learn
- Streamlit
- Joblib
- Jupyter Notebook
- TF-IDF Vectorization
- Cosine Similarity
- Linear Regression
- Decision Tree Classifier
- Random Forest Classifier
- Regression Modeling
- One-Hot Encoding
- Mean Absolute Error (MAE)
- Accuracy, Precision, Recall, and F1-score

## Project Structure

```text
Netflix_Project/
│
├── screenshots/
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
├── Task_5_Machine_Learning_Classification/
│   └── Netflix_Classification_Model.ipynb
│
├── Task_6_Business_Insights_Dashboard/
│   ├── app.py
│   ├── Netflix_Business_Insights.ipynb
│   └── models/
│       ├── model_features.pkl
│       └── movie_duration_model.pkl
│
├── requirements.txt
└── README.md
```

## Dataset

The project uses the Netflix Movies and TV Shows dataset containing 8,807 records and 12 columns.

- Total titles: 8,807
- Movies: 6,131
- TV Shows: 2,676
- Original columns: 12

The cleaned dataset was reused across multiple project tasks.

For Task 3, four duplicate records were removed, resulting in 8,803 records.

## Key Findings

- Netflix Movies represent the larger share of the dataset.
- United States is the top content-producing country.
- India ranks second in content production.
- The highest yearly release count in the dataset was recorded in 2018, with 1,147 titles.
- The recent-period forecasting model performed better than the first Linear Regression model.
- Random Forest achieved 76.11% accuracy in the revised classification task.
- The movie duration prediction model achieved an MAE of 15.95 minutes.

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

Mean Absolute Error (MAE) was used to compare the performance of two forecasting models on the same testing period.

## Machine Learning Classification Methodology

### Feature Selection

Release year, rating, and country were selected as features to classify Netflix content into Movies and TV Shows.

### Model Training

Decision Tree and Random Forest classification algorithms were trained using an 80/20 training-testing split.

### Model Evaluation

Accuracy, Precision, Recall, F1-score, and Confusion Matrix were used to evaluate and compare the classification models.

### Feature Leakage Prevention

The genre feature was removed after identifying a direct relationship between TV-related genre labels and the target category.

## Limitations

- Recommendations are based on available content features.
- User viewing history and personal preferences are not considered.
- Similarity scores do not represent recommendation accuracy.
- Trend predictions depend on historical release-year patterns.
- The dataset contains release-year information only up to 2021, so future predictions are estimates.
- Linear Regression may not capture sudden changes in content release patterns.
- The classification model performs less effectively on TV Shows than Movies.
- Movie duration predictions are estimates and have limited predictive accuracy.
- Classification and prediction results depend on the selected features and dataset.

## Conclusion

This project demonstrates a practical Data Science workflow using Python, starting from data cleaning and exploratory analysis to recommendation systems, trend prediction, machine learning classification, and an interactive business insights dashboard.

It provides hands-on experience in data preprocessing, visualization, feature engineering, text vectorization, similarity analysis, predictive modeling, classification, model evaluation, and dashboard development.

## Author

**Akash Chaware**
