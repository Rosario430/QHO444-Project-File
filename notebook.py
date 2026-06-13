#!/usr/bin/env python
# coding: utf-8

# """
# This module is responsible for the overall program flow. It controls how the user interacts with the
# program and how the program behaves. It uses the other modules to interact with the user, carry out
# processing, and for visualising information.
# 
# Note:   any user input/output should be done in the module 'tui'
#         any processing should be done in the module 'process'
#         any visualisation should be done in the module 'visual'
# """
# 
# 
# 
# 

# In[3]:


import csv
import json

from process import *
from visual import *
from tui import *


class Exporter:

    def __init__(self, data):
        self.data = data

    def generate_summary(self):

        summary = {}

        for row in self.data:

            park = row[4]
            rating = int(row[1])
            country = row[3]

            if park not in summary:

                summary[park] = {
                    "reviews": 0,
                    "positive": 0,
                    "total_score": 0,
                    "countries": set()
                }

            summary[park]["reviews"] += 1

            if rating >= 4:
                summary[park]["positive"] += 1

            summary[park]["total_score"] += rating

            summary[park]["countries"].add(country)

        final = []

        for park in summary:

            avg = (
                summary[park]["total_score"] /
                summary[park]["reviews"]
            )

            final.append({
                "Park": park,
                "Reviews": summary[park]["reviews"],
                "Positive Reviews": summary[park]["positive"],
                "Average Score": round(avg, 2),
                "Countries": len(summary[park]["countries"])
            })

        return final

    def export_txt(self):

        data = self.generate_summary()

        with open("park_summary.txt", "w") as file:

            for row in data:
                file.write(str(row) + "\n")

    def export_csv(self):

        data = self.generate_summary()

        with open(
            "park_summary.csv",
            "w",
            newline="",
            encoding="utf-8"
        ) as file:

            writer = csv.DictWriter(
                file,
                fieldnames=data[0].keys()
            )

            writer.writeheader()
            writer.writerows(data)

    def export_json(self):

        data = self.generate_summary()

        with open(
            "park_summary.json",
            "w",
            encoding="utf-8"
        ) as file:

            json.dump(data, file, indent=4)


def main():

    display_title()

    filename = r"C:\Users\Tanmayee\OneDrive\Documents\Personal\Infinite Solutions\ID7248\data\disneyland_reviews.csv"

    data = load_data(filename)

    print(f"\nDataset loaded successfully.")
    print(f"Rows loaded: {len(data)}")

    while True:

        choice = main_menu()

        if choice == "A":

            print("\nYou selected View Data")

            sub = view_menu()

            if sub == "A":

                park = input("Enter Park: ")

                reviews = get_reviews_by_park(data, park)

                for review in reviews:
                    print(review)

            elif sub == "B":

                park = input("Enter Park: ")
                location = input("Enter Location: ")

                count = count_reviews_by_park_location(
                    data,
                    park,
                    location
                )

                print(f"\nReviews: {count}")

            elif sub == "C":

                park = input("Enter Park: ")
                year = input("Enter Year: ")

                avg = average_score_by_year_park(
                    data,
                    park,
                    year
                )

                print(f"Average Rating = {avg}")

            elif sub == "D":

                results = average_score_per_park_location(data)

                for park in results:

                    print("\n", park)

                    for location in results[park]:
                        print(
                            location,
                            ":",
                            results[park][location]
                        )

        elif choice == "B":

            print("\nYou selected Visualise Data")

            sub = visual_menu()

            if sub == "A":
                reviews_per_park_pie(data)

            elif sub == "B":

                park = input("Enter Park: ")

                top_locations_for_park(
                    data,
                    park
                )

            elif sub == "C":

                park = input("Enter Park: ")

                monthly_average_rating(
                    data,
                    park
                )

        elif choice == "C":

            exporter = Exporter(data)

            export_choice = export_menu()

            if export_choice == "A":
                exporter.export_txt()

            elif export_choice == "B":
                exporter.export_csv()

            elif export_choice == "C":
                exporter.export_json()

            print("Export complete.")

        elif choice == "X":

            print("Program Closed.")
            break

        else:

            print("Invalid menu choice.")


if __name__ == "__main__":
    main()


# In[ ]:




