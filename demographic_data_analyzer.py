import pandas as pd

def calculate_demographic_data(print_data=True):

    # Read data
    df = pd.read_csv('adult.data.csv')

    # 1. Number of each race
    race_count = df['race'].value_counts()

    # 2. Average age of men
    average_age_men = round(
        df[df['sex'] == 'Male']['age'].mean(), 1
    )

    # 3. Percentage of people with Bachelor's degree
    percentage_bachelors = round(
        (df['education'] == 'Bachelors').mean() * 100, 1
    )

    # 4. People with advanced education
    higher_education = df['education'].isin(
        ['Bachelors', 'Masters', 'Doctorate']
    )

    # 5. People without advanced education
    lower_education = ~higher_education

    # 6. Percentage of advanced education earners >50K
    higher_education_rich = round(
        (df[higher_education]['salary'] == '>50K').mean() * 100, 1
    )

    # 7. Percentage of people without advanced education earning >50K
    lower_education_rich = round(
        (df[lower_education]['salary'] == '>50K').mean() * 100, 1
    )

    # 8. Minimum number of hours worked per week
    min_work_hours = df['hours-per-week'].min()

    # 9. People working minimum hours
    num_min_workers = df[
        df['hours-per-week'] == min_work_hours
    ]

    # 10. Percentage of minimum-hour workers earning >50K
    rich_percentage = round(
        (num_min_workers['salary'] == '>50K').mean() * 100, 1
    )

    # 11. Country with highest percentage of people earning >50K
    country_count = df['native-country'].value_counts()

    country_earning = df[
        df['salary'] == '>50K'
    ]['native-country'].value_counts()

    highest_earning_country_percentage = round(
        (country_earning / country_count * 100).max(), 1
    )

    highest_earning_country = (
        country_earning / country_count * 100
    ).idxmax()

    # 12. Most popular occupation among people earning >50K in India
    top_IN_occupation = df[
        (df['native-country'] == 'India') &
        (df['salary'] == '>50K')
    ]['occupation'].value_counts().idxmax()

    # Print results
    if print_data:
        print("Number of each race:\n", race_count)
        print("Average age of men:", average_age_men)
        print("Percentage with Bachelors degrees:", percentage_bachelors)
        print("Percentage with higher education that earn >50K:",
              higher_education_rich)
        print("Percentage without higher education that earn >50K:",
              lower_education_rich)
        print("Minimum work hours:", min_work_hours)
        print("Percentage of rich among those who work minimum hours:",
              rich_percentage)
        print("Country with highest percentage of rich:", highest_earning_country)
        print("Highest percentage of rich people in country:",
              highest_earning_country_percentage)
        print("Top occupations in India:", top_IN_occupation)

    return {
        'race_count': race_count,
        'average_age_men': average_age_men,
        'percentage_bachelors': percentage_bachelors,
        'higher_education_rich': higher_education_rich,
        'lower_education_rich': lower_education_rich,
        'min_work_hours': min_work_hours,
        'rich_percentage': rich_percentage,
        'highest_earning_country': highest_earning_country,
        'highest_earning_country_percentage': highest_earning_country_percentage,
        'top_IN_occupation': top_IN_occupation
    }