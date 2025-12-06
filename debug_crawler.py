from playwright.sync_api import sync_playwright
import time


def debug_104_robust():
    with sync_playwright() as p:
        # Launch browser
        browser = p.chromium.launch(headless=False, args=["--start-maximized"])
        context = browser.new_context(viewport={"width": 1920, "height": 1080})
        page = context.new_page()

        print("1. Going to 104 Homepage...")
        page.goto("https://www.104.com.tw/jobs/main/", wait_until="domcontentloaded")
        time.sleep(3)  # Wait for animations

        # --- ATTEMPT TO FIND INPUT BOX ---
        print("2. Looking for search box...")

        # List of likely selectors for 104 (They change often!)
        selectors = [
            "input#ikeyword",  # The classic ID
            "input[placeholder*='職務']",  # Look for placeholder text containing "Job"
            "input[type='text']",  # Any text input (risky but often works)
            "div.index-search-bar input"  # Inside the search bar div
        ]

        input_box = None
        for sel in selectors:
            if page.locator(sel).first.is_visible():
                print(f"✅ Found input box using: {sel}")
                input_box = page.locator(sel).first
                break

        if input_box:
            input_box.click()
            time.sleep(0.5)
            input_box.fill("Software Engineer")
            print("Typed keyword!")

            # Press Enter
            page.keyboard.press("Enter")
        else:
            print("❌ Could not find the input box automatically.")

        # --- PAUSE FOR YOU TO INSPECT ---
        print("\n" + "=" * 40)
        print("⏸️  PAUSED!")
        print("1. If the text is NOT there, type it manually now.")
        print("2. Click the 'Search' button manually if it didn't search.")
        print("3. Look at the Inspector window to see the job list selectors.")
        print("Press the 'Resume' (Play) button in the Inspector to close.")
        print("=" * 40)
        page.pause()

        browser.close()


if __name__ == "__main__":
    debug_104_robust()