from playwright.sync_api import sync_playwright

# Start Playwright
with sync_playwright() as p:
    # Launch a browser (Chromium in this case)
    browser = p.chromium.launch(headless=False)  # Set headless=False to see the browser
    page = browser.new_page()

    # Go to Google
    page.goto("https://www.google.com")

    # Find the search input field and type a query
    page.fill('input[name="q"]', 'Playwright Python')  # Search query
    page.press('input[name="q"]', 'Enter')  # Press Enter to start the search

    # Wait for search results to load (you can adjust the timeout)
    page.wait_for_selector('#search', timeout=10000)

    # Optionally, print the title of the page
    print(page.title())

    # Close the browser
    browser.close()
