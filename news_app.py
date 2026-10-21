'''
Use the NewsAPI and the requests module to fetch the daily news related to different topics.
Go to https://newsapi.org/
and explore the various operations to build you application
'''
# It fetches news from 3 days ago 
import requests
import sys
from datetime import date, timedelta
from dotenv import load_dotenv
import os

load_dotenv()
api_key = os.getenv("NEWS_API_KEY")

url = "https://newsapi.org/v2/everything"
print("~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~WELCOME TO THE NEWS APP~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~")
def request_data():
    try:
        response = requests.get(url, params = params, timeout = 10)
        print(response.status_code)
        response.raise_for_status()
        data = response.json()
        if data['status'] == 'ok':
            if data['articles'] == []:
                print("No articles found for this topic!")
            else:
                print("Articles found:", data["totalResults"])
        if data["status"] != "ok":
                print(data.get("message", "Unknown API error"))
                sys.exit()

    except requests.exceptions.RequestException as e:
        print(f"Request failed: {e}")
        if e.response is not None:
            print(e.response.text)
        sys.exit()
    else:
        return data
    
def display_details(data):
    if data['articles']:
        for article in data['articles']:
            print(f"Title: {article['title']}")
            print(f"Description: {article['description']}")
            print(f"URL: {article['url']}")
            print("\n")

three_days_ago = (date.today() - timedelta(days = 3)).isoformat()
params = {
    "from": three_days_ago,
    "sortBy": "publishedAt",
    "pageSize": 10,
    "apiKey": api_key
}

while True:

    print("What news do you want to see?")
    print(f"1. Sports")
    print(f"2. Business")
    print(f"3. Technology")
    print(f"4. Artificial intelligence")
    print(f"5. Science")
    print(f"6. Exit")
    x = input("Enter your choice as the option number(1, 2, 3, 4, 5, 6): ")

    match x.lower():
        case "1":
            params["q"] = "sports"  
            data = request_data()
            display_details(data)
        case "2":
            params["q"] = "business"  
            data = request_data()
            display_details(data)        
        case "3":
            params["q"] = "technology"  
            data = request_data()
            display_details(data)
        case "4":
            params["q"] = "artificial intelligence"  
            data = request_data()
            display_details(data)    
        case "5":
            params["q"] = "science"  
            data = request_data()
            display_details(data)  
        case "6":
            print("Exiting Program!")
            break
        case _:
            print("Invalid input, please try again!")

