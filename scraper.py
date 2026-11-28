import requests
from bs4 import BeautifulSoup
import csv
import json
import time
import argparse
import logging

logging.basicConfig(level=logging.INFO, format='%(levelname)s: %(message)s')

def scrape_headlines(url, keyword=None, limit=10):
    headers = {
        'User-Agent': 'Mozilla/5.0 (Learning Project - Web Scraper)'
    }
    try:
        logging.info(f"Fetching {url} ...")
        response = requests.get(url, headers=headers, timeout=10)
        response.raise_for_status()
    except requests.exceptions.RequestException as e:
        logging.error(f"Error fetching page: {e}")
        return []

    soup = BeautifulSoup(response.text, 'html.parser')
    headlines = []

    # Hacker News structure: a.titleline > a for title, span.age > a for time
    for item in soup.select('span.titleline > a'):
        title = item.get_text(strip=True)
        link = item.get('href', '')

        # Make relative links full links
        if link.startswith('item?'):
            link = 'https://news.ycombinator.com/' + link

        # Find time - it's in the next row
        time_text = ""
        parent_tr = item.find_parent('tr')
        if parent_tr:
            next_tr = parent_tr.find_next_sibling('tr')
            if next_tr:
                age_tag = next_tr.select_one('span.age > a')
                if age_tag:
                    time_text = age_tag.get_text(strip=True)

        if keyword and keyword.lower() not in title.lower():
            continue

        headlines.append({
            'title': title,
            'url': link,
            'time': time_text
        })

        if len(headlines) >= limit:
            break

    # Be polite - delay so we don't hammer the server
    time.sleep(1)
    logging.info(f"Found {len(headlines)} headlines")
    return headlines

def save_to_csv(headlines, filename):
    with open(filename, 'w', newline='', encoding='utf-8') as f:
        writer = csv.DictWriter(f, fieldnames=['title', 'url', 'time'])
        writer.writeheader()
        writer.writerows(headlines)
    logging.info(f"Saved CSV file to {filename}")

def save_to_json(headlines, filename):
    with open(filename, 'w', encoding='utf-8') as f:
        json.dump(headlines, f, indent=2, ensure_ascii=False)
    logging.info(f"Saved JSON file to {filename}")

if __name__ == '__main__':
    parser = argparse.ArgumentParser(description='Scrape headlines')
    parser.add_argument('--url', default='https://news.ycombinator.com/', help='News site URL')
    parser.add_argument('--keyword', default=None, help='Filter by keyword')
    parser.add_argument('--limit', type=int, default=10, help='How many headlines')
    parser.add_argument('--output', default='headlines.csv', help='Output file .csv or .json')
    args = parser.parse_args()

    results = scrape_headlines(args.url, args.keyword, args.limit)

    for h in results:
        print(f"- {h['title']} | {h['time']} | {h['url']}")

    if args.output.endswith('.json'):
        save_to_json(results, args.output)
    else:
        save_to_csv(results, args.output)