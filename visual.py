#!/usr/bin/env python
# coding: utf-8

# In[1]:


import matplotlib.pyplot as plt
from collections import defaultdict


def reviews_per_park_pie(data):

    parks = defaultdict(int)

    for row in data:
        parks[row[4]] += 1

    plt.figure(figsize=(8, 8))

    plt.pie(
        parks.values(),
        labels=parks.keys(),
        autopct="%1.1f%%"
    )

    plt.title("Reviews per Park")

    plt.show()


def top_locations_for_park(data, park):

    locations = defaultdict(list)

    for row in data:

        if row[4].lower() == park.lower():

            locations[row[3]].append(int(row[1]))

    averages = {}

    for location in locations:
        averages[location] = (
            sum(locations[location]) /
            len(locations[location])
        )

    top10 = sorted(
        averages.items(),
        key=lambda x: x[1],
        reverse=True
    )[:10]

    names = [x[0] for x in top10]
    scores = [x[1] for x in top10]

    plt.figure(figsize=(12, 6))
    plt.bar(names, scores)

    plt.xticks(rotation=45)
    plt.ylabel("Average Rating")
    plt.title(f"Top 10 Locations for {park}")

    plt.tight_layout()
    plt.show()


from collections import defaultdict
import matplotlib.pyplot as plt


def monthly_average_rating(data, park):

    months = defaultdict(list)

    for row in data:

        if row[4].lower() == park.lower():

            try:
                date_parts = row[2].split("-")

                if len(date_parts) < 2:
                    continue

                month = int(date_parts[1])

                if 1 <= month <= 12:
                    months[month].append(int(row[1]))

            except:
                continue

    month_names = [
        "Jan","Feb","Mar","Apr","May","Jun",
        "Jul","Aug","Sep","Oct","Nov","Dec"
    ]

    averages = []

    for month in range(1, 13):

        if month in months:
            avg = sum(months[month]) / len(months[month])
        else:
            avg = 0

        averages.append(avg)

    plt.figure(figsize=(10,5))
    plt.bar(month_names, averages)

    plt.xlabel("Month")
    plt.ylabel("Average Rating")
    plt.title(f"Average Monthly Rating - {park}")

    plt.show()


# In[ ]:




