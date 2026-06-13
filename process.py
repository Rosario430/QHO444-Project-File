#!/usr/bin/env python
# coding: utf-8

# In[1]:


import csv
from collections import defaultdict


def load_data(filename):
    data = []

    with open(filename, "r", encoding="utf-8") as file:
        reader = csv.reader(file)

        next(reader)

        for row in reader:
            data.append(row)

    return data


def get_reviews_by_park(data, park):
    reviews = []

    for row in data:
        if row[4].lower() == park.lower():
            reviews.append(row)

    return reviews


def count_reviews_by_park_location(data, park, location):
    count = 0

    for row in data:
        if row[4].lower() == park.lower() and row[3].lower() == location.lower():
            count += 1

    return count


def average_score_by_year_park(data, park, year):
    scores = []

    for row in data:
        review_year = row[2].split("-")[0]

        if row[4].lower() == park.lower() and review_year == str(year):
            scores.append(int(row[1]))

    if len(scores) == 0:
        return None

    return round(sum(scores) / len(scores), 2)


def average_score_per_park_location(data):

    result = defaultdict(lambda: defaultdict(list))

    for row in data:
        score = int(row[1])
        location = row[3]
        park = row[4]

        result[park][location].append(score)

    output = {}

    for park in result:
        output[park] = {}

        for location in result[park]:
            avg = sum(result[park][location]) / len(result[park][location])
            output[park][location] = round(avg, 2)

    return output


# In[ ]:




