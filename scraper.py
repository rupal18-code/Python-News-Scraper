import requests
from bs4 import BeautifulSoup
import csv

url = "https://www.python.org/blogs/"

try:
    # Send a request to the website
    response = requests.get(url)

    # Check for HTTP errors
    response.raise_for_status()

    # Parse the HTML content
    soup = BeautifulSoup(response.text, "html.parser")

    # Find all h2 tags (headlines)
    titles = soup.find_all("h2")

    # Save headlines to a CSV file
    with open("headlines.csv", "w", newline="", encoding="utf-8") as file:
        writer = csv.writer(file)

        # Write header row
        writer.writerow(["Headline"])

        print("\nLatest Headlines:\n")

        for title in titles:
            headline = title.get_text(strip=True)

            print(headline)

            writer.writerow([headline])

    print("\nData saved to headlines.csv")

except requests.exceptions.RequestException as e:
    print("Error accessing the website:")
    print(e)