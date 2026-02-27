import pandas as pd

# Load the dataset
df = pd.read_csv('adult.data.csv')

# 1. How many people of each race are represented in this dataset?
race_count = df['race'].value_counts()

# 2. What is the average age of men?
average_age_men = round(df[df['sex'] == 'Male']['age'].mean(), 1)

# 3. What is the percentage of people who have a Bachelor's degree?
percentage_bachelors = round(
    (df[df['education'] == 'Bachelors'].shape[0] / df.shape[0]) * 100, 1
)

# 4. What percentage of people with advanced education (Bachelors, Masters, or Doctorate) make more than 50K?
advanced_education = df[df['education'].isin(['Bachelors', 'Masters', 'Doctorate'])]
percentage_advanced_over_50k = round(
    (advanced_education[advanced_education['salary'] == '>50K'].shape[0] / 
     advanced_education.shape[0]) * 100, 1
)

# 5. What percentage of people without advanced education make more than 50K?
no_advanced_education = df[~df['education'].isin(['Bachelors', 'Masters', 'Doctorate'])]
percentage_no_advanced_over_50k = round(
    (no_advanced_education[no_advanced_education['salary'] == '>50K'].shape[0] / 
     no_advanced_education.shape[0]) * 100, 1
)

# 6. What is the minimum number of hours a person works per week?
min_hours_per_week = df['hours-per-week'].min()

# 7. What percentage of the people who work the minimum number of hours per week have a salary of more than 50K?
min_hours_workers = df[df['hours-per-week'] == min_hours_per_week]
percentage_min_hours_over_50k = round(
    (min_hours_workers[min_hours_workers['salary'] == '>50K'].shape[0] / 
     min_hours_workers.shape[0]) * 100, 1
)

# 8. What country has the highest percentage of people that earn >50K and what is that percentage?
countries_over_50k = df[df['salary'] == '>50K'].groupby('native-country').size()
countries_total = df.groupby('native-country').size()
country_percentages = (countries_over_50k / countries_total * 100).sort_values(ascending=False)
highest_earning_country = country_percentages.idxmax()
highest_earning_country_percentage = round(country_percentages.max(), 1)

# 9. Identify the most popular occupation for those who earn >50K in India.
india_over_50k = df[(df['native-country'] == 'India') & (df['salary'] == '>50K')]
most_popular_occupation_india = india_over_50k['occupation'].value_counts().idxmax()