import os
import time
from urllib.parse import urljoin, urlparse
from collections import deque
from bs4 import BeautifulSoup
from playwright.sync_api import sync_playwright

OUTPUT_DIR = "data/raw"
os.makedirs(OUTPUT_DIR, exist_ok=True)

START_URLS = [
    "https://docs.aws.amazon.com/AmazonECS/latest/developerguide/",
    "https://docs.aws.amazon.com/lambda/latest/dg/",
    "https://docs.aws.amazon.com/AWSEC2/latest/UserGuide/",
    "https://docs.aws.amazon.com/elasticloadbalancing/latest/application/",
    "https://docs.aws.amazon.com/apigateway/latest/developerguide/",
    "https://docs.aws.amazon.com/AmazonRDS/latest/UserGuide/",
]

MAX_PAGES = 150   # browser scraping is slower
VISITED = set()


def is_valid(url):
    parsed = urlparse(url)
    return "docs.aws.amazon.com" in parsed.netloc


def save_text(url, html):
    soup = BeautifulSoup(html, "html.parser")

    # extract readable content
    text = soup.get_text(separator=" ", strip=True)

    if len(text.split()) < 80:
        return False
    
    filename = url.replace("https://", "").replace("http://", "").replace("/", "_") + ".txt"
    filepath = os.path.join(OUTPUT_DIR, filename)

    with open(filepath, "w", encoding="utf-8") as f:
        f.write(text)
    
    return True


def crawl():
    with sync_playwright() as p:
        browser = p.chromium.launch(headless=True)
        page = browser.new_page()

        queue = deque(START_URLS)
        count = 0

        while queue and count < MAX_PAGES:
            url = queue.popleft()
            if url in VISITED:
                continue
            VISITED.add(url)

            print(f"[{count+1}/{MAX_PAGES}] Loading: {url}")

            try:
                page.goto(url, wait_until="networkidle", timeout=30000)
                html = page.content()

                if save_text(url, html):
                    count += 1

                # collect links
                links = page.eval_on_selector_all("a", "elements => elements.map(e => e.href)")
                for link in links:
                    if is_valid(link) and link not in VISITED:
                        queue.append(link)

            except Exception as e:
                print("Error:", e)
                continue

            time.sleep(0.3)

        browser.close()
        print("Crawling finished with Playwright!")


if __name__ == "__main__":
    crawl()
