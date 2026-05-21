# STEP 1: Import Libraries

import requests
from bs4 import BeautifulSoup
import pandas as pd


# STEP 2: Website URL

url = "https://realpython.github.io/fake-jobs/"


# STEP 3: Send Request to Website

response = requests.get(url)

print("Website Response Code:", response.status_code)


# STEP 4: Convert HTML into Soup Object

soup = BeautifulSoup(response.text, 'html.parser')


# STEP 5: Find All Job Cards

jobs = soup.find_all('div', class_='card-content')


# STEP 6: Create Empty Lists

job_titles = []
company_names = []
locations = []
apply_links = []


# STEP 7: Extract Data

for job in jobs:

    # Job Title
    title = job.find('h2', class_='title')

    if title:
        job_titles.append(title.text.strip())
    else:
        job_titles.append("Not Available")

    # Company Name
    company = job.find('h3', class_='company')

    if company:
        company_names.append(company.text.strip())
    else:
        company_names.append("Not Available")

    # Location
    location = job.find('p', class_='location')

    if location:
        locations.append(location.text.strip())
    else:
        locations.append("Not Available")

    # Apply Link
    link = job.find_all('a')

    if link:
        apply_links.append(link[1]['href'])
    else:
        apply_links.append("Not Available")


# STEP 8: Create DataFrame

data = pd.DataFrame({
    "Job Title": job_titles,
    "Company": company_names,
    "Location": locations,
    "Apply Link": apply_links
})


# STEP 9: Display Data

print("\nCollected Internship/Job Data:\n")

print(data.head())


# STEP 10: Save to CSV

data.to_csv("internships.csv", index=False)

print("\nData Saved Successfully!")