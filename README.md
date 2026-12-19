# Netflix Data Analysis Project

## Project Overview

This project focuses on analyzing Netflix Movies and TV Shows data using Python. It covers three major stages: Data Cleaning, Exploratory Data Analysis (EDA), and Content-Based Recommendation System Development.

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
- Combined important content features such as type, genres, and descriptions.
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

## Project Structure

```text
Netflix-Data-Analysis/
│
├── screenshots/
│   ├── 01_Dataset_Processing.png
│   ├── 02_Stranger_Things_Recommendations.png
│   └── 03_Umbrella_Academy_Recommendations.png
│
├── Task_1_Data_Cleaning/
│
├── Task_2_EDA/
│
├── Task_3_Recommendation_System/
│   └── Netflix_Recommendation_System.ipynb
│
└── README.md
```

## Dataset

The project uses the Netflix Movies and TV Shows dataset containing 8,807 records and 12 columns.

The cleaned dataset was reused for the recommendation system.

For Task 3:
- Original records: 8,807
- Duplicate records removed: 4
- Records after cleaning: 8,803

Duplicate records were identified using title, type, and release year.

## Key Findings

- Total titles: 8,807
- Movies: 6,131
- TV Shows: 2,676
- Average movie duration: 99.56 minutes
- Average TV Show seasons: 1.76
- Top content-producing country: United States
- India ranks second in content production.

## Recommendation System Methodology

### TF-IDF Vectorization

TF-IDF converts textual information into numerical features so that the system can compare Netflix titles.

### Cosine Similarity

Cosine Similarity measures the similarity between titles based on their numerical feature vectors.

The recommendation model gives additional importance to genres to improve the relevance of recommendations.

## Limitations

- Recommendations are based on available content features.
- User viewing history and personal preferences are not considered.
- Similarity scores do not represent prediction accuracy.
- The system uses content-based filtering rather than collaborative filtering.

## Conclusion

This project demonstrates a practical Data Science workflow using Python, starting from data cleaning and exploratory analysis to developing a content-based recommendation system.

It provides hands-on experience in data preprocessing, data visualization, text vectorization, and similarity-based recommendations.

## Author

**Akash Chaware**