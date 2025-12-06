import pandas as pd
from playwright.sync_api import sync_playwright
import time


def crawl_104_jobs(keyword="Python"):
    data = []

    with sync_playwright() as p:
        browser = p.chromium.launch(headless=False, args=["--start-maximized"])
        context = browser.new_context(viewport={"width": 1920, "height": 1080})
        page = context.new_page()

        print(f"1. Searching for '{keyword}'...")
        url = f"https://www.104.com.tw/jobs/search/?keyword={keyword}&jobsource=index_s&ro=0&mode=s"
        page.goto(url, wait_until="domcontentloaded")

        print("2. Scrolling to load jobs...")
        time.sleep(3)
        for _ in range(3):
            page.mouse.wheel(0, 2000)
            time.sleep(1)

        print("3. finding links...")

        # STRATEGY: Find EVERY link on the page that contains "/job/" in the URL
        # This bypasses all 'div', 'article', 'class' names.
        job_links = page.locator('a[href*="/job/"]').all()

        print(f"Found {len(job_links)} potential links.")

        seen_titles = set()

        for link in job_links:
            try:
                # Get the text (Title) and URL
                title = link.inner_text().strip()
                href = link.get_attribute("href")

                # Cleanup: Filter out garbage links
                if not title or len(title) < 2: continue
                if "javascript" in href: continue

                # Cleanup: 104 often puts "https:" missing
                full_link = "https:" + href if href.startswith("//") else href

                # Avoid duplicates (104 sometimes has the same link twice)
                if title in seen_titles: continue
                seen_titles.add(title)

                print(f"Captured: {title}")
                data.append({
                    "title": title,
                    "description": f"Job Title: {title}. Apply at {full_link}",
                    "link": full_link
                })
            except:
                continue

        browser.close()

    return data


if __name__ == "__main__":
    jobs = crawl_104_jobs(keyword="Software Engineer")

    if jobs:
        # Save and Append
        try:
            old_df = pd.read_csv("jobs.csv")
            new_df = pd.DataFrame(jobs)
            combined = pd.concat([old_df, new_df]).drop_duplicates(subset=['title'], keep='last')
        except:
            combined = pd.DataFrame(jobs)

        combined.to_csv("jobs.csv", index=False)
        print(f"\n✅ SUCCESS! Database updated. Total jobs: {len(combined)}")
    else:
        print("\n❌ No jobs found. 104 might be blocking the specific URL format.")