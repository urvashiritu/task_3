import requests
from bs4 import BeautifulSoup
from datetime import datetime

print("="*60)
print("📰 NEWS HEADLINE SCRAPER")
print("="*60)

# ------------------------------------------
# SETTINGS
# ------------------------------------------

URL = "https://www.bbc.com/news"   # you can change site

HEADERS = {
    "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64)"
}

# ------------------------------------------
# FUNCTION: SCRAPE HEADLINES
# ------------------------------------------

def get_headlines(url):
    try:
        response = requests.get(url, headers=HEADERS)

        # Check status
        if response.status_code != 200:
            print(f"❌ Failed to fetch page (Status: {response.status_code})")
            return []

        soup = BeautifulSoup(response.text, "html.parser")

        # BBC uses h2 for headlines
        headlines = soup.find_all("h2")

        clean_headlines = []

        for h in headlines:
            text = h.text.strip()

            # Filter small/unwanted text
            if len(text) > 30:
                clean_headlines.append(text)

        # Remove duplicates
        unique_headlines = list(set(clean_headlines))

        return unique_headlines

    except Exception as e:
        print("⚠️ Error occurred:", e)
        return []

# ------------------------------------------
# FUNCTION: SAVE TO FILE
# ------------------------------------------

def save_to_file(headlines):
    filename = "headlines.txt"

    with open(filename, "w", encoding="utf-8") as f:
        f.write("📰 NEWS HEADLINES\n")
        f.write("="*50 + "\n")
        f.write(f"Fetched on: {datetime.now()}\n\n")

        for i, headline in enumerate(headlines, 1):
            f.write(f"{i}. {headline}\n")

    print(f"\n✅ Headlines saved to {filename}")

# ------------------------------------------
# MAIN PROGRAM
# ------------------------------------------

headlines = get_headlines(URL)

if headlines:
    print("\n🔥 Top Headlines:\n")

    for i, h in enumerate(headlines[:10], 1):
        print(f"{i}. {h}")

    save_to_file(headlines)

else:
    print("❌ No headlines found.")