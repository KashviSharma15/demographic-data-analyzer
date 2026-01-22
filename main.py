import demographic_data_analyzer as dda

def main():
    print("Race count:\n", dda.race_count)
    print("Average age of men:", dda.average_age_men)
    print("Percentage with Bachelor's:", dda.percentage_bachelors)
    print("Higher education rich:", dda.higher_education_rich)
    print("Lower education rich:", dda.lower_education_rich)
    print("Minimum work hours:", dda.min_work_hours)
    print("Rich percentage among min hour workers:", dda.rich_percentage)
    print("Highest earning country:", dda.highest_earning_country)
    print("Highest earning country percentage:", dda.highest_earning_country_percentage)
    print("Top occupation in India for >50K:", dda.top_IN_occupation)

if __name__ == "__main__":
    main()
