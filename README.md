# Python News App

A Python-based news application that fetches recent news articles using the [NewsAPI](https://newsapi.org/).

## Features
- Browse news by category: Sports, Business, Technology, Artificial Intelligence, and Science.
- Fetch articles published from the last three days.
- Display article titles, descriptions, and URLs.
- Handle request errors and API responses.
- Securely load the API key using environment variables.

## Requirements
- Python 3
- NewsAPI API key

## Setup

1. Clone this repository.
2. Install the required packages:

   ```bash
   pip install -r requirements.txt
   ```

3. Create a `.env` file in the project folder and add your API key:

   ```text
   NEWS_API_KEY=your_api_key_here
   ```

4. Run the application:

   ```bash
   python news_app.py
   ```

## Note
You need your own NewsAPI API key to use this application. Never share or commit your `.env` file.