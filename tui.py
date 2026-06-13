#!/usr/bin/env python
# coding: utf-8

# In[1]:


def display_title():

    title = "Disney Analyser"

    print("-" * len(title))
    print(title)
    print("-" * len(title))


def main_menu():

    print("\nPlease enter the letter which corresponds with your desired menu choice:\n")

    print("[A] View Data")
    print("[B] Visualise Data")
    print("[C] Export Data")
    print("[X] Exit")

    return input("\nChoice: ").upper()


def view_menu():

    print("\nPlease enter one of the following options:\n")

    print("[A] View Reviews by Park")
    print("[B] Number of Reviews by Park and Reviewer Location")
    print("[C] Average Score per Year by Park")
    print("[D] Average Score per Park by Reviewer Location")

    return input("\nChoice: ").upper()


def visual_menu():

    print("\nPlease enter one of the following options:\n")

    print("[A] Most Reviewed Parks")
    print("[B] Park Ranking by Nationality")
    print("[C] Most Popular Month by Park")

    return input("\nChoice: ").upper()


def export_menu():

    print("\nChoose Export Format\n")

    print("[A] TXT")
    print("[B] CSV")
    print("[C] JSON")

    return input("Choice: ").upper()


# In[ ]:




