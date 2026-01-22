import pandas as pd

# Load the dataset
df = pd.read_csv('adult.data.csv')

# 1. How many of each race?
race_count = df['race'].value_counts()

# 2. Average age of men
average_age_men = round(df[df['sex'] == 'Male']['age'].mean(), 1)

# 3. Percentage with Bachelor's degree
percentage_bachelors = round((df['education'] == 'Bachelors').mean() * 100, 1)

# 4. Advanced education
advanced_education = ['Bachelors', 'Masters', 'Doctorate']

# Percentage of people with advanced education earning >50K
adv_ed = df[df['education'].isin(advanced_education)]
higher_education_rich = round((adv_ed['salary'] == '>50K').mean() * 100, 1)

# Percentage of people without advanced education earning >50K
no_adv_ed = df[~df['education'].isin(advanced_education)]
lower_education_rich = round((no_adv_ed['salary'] == '>50K').mean() * 100, 1)

# 6. Minimum hours worked per week
min_work_hours = df['hours-per-week'].min()

# 7. Percentage of rich among those who work minimum hours
min_workers = df[df['hours-per-week'] == min_work_hours]
rich_percentage = round((min_workers['salary'] == '>50K').mean() * 100, 1)

# 8. Country with highest percentage of people earning >50K
country_salary = df.groupby('native-country')['salary'].apply(lambda x: (x=='>50K').mean() * 100)
highest_earning_country = country_salary.idxmax()
highest_earning_country_percentage = round(country_salary.max(), 1)

# 9. Most popular occupation in India among >50K earners
top_IN_occupation = df[(df['native-country']=='India') & (df['salary']=='>50K')]['occupation'].mode()[0]
