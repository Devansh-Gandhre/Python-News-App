# Python News App

A Python-based news application that fetches recent news articles using the [NewsAPI](https://newsapi.org/).

## Features

- Search for news using any topic or keyword.
- Fetch recent articles from three days ago onward.
- Display article titles, descriptions, and URLs.
- Display up to 10 articles per search.
- Handle empty input and whitespace-only searches.
- Exit the application using the `exit` command.
- Handle request errors and API responses.
- Securely load the API key using environment variables.

## Requirements

- Python 3
- A NewsAPI API key
- `requests`
- `python-dotenv`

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

## Usage

Enter a topic or keyword when prompted to search for news.

- Enter `cricket` to search for cricket-related news.
- Enter `artificial intelligence` to search for AI-related news.
- Press Enter without typing anything to receive an empty-input message.
- Enter `exit` to close the application.

## Note

You need your own NewsAPI API key to use this application. Keep your `.env` file private and do not commit it to GitHub.