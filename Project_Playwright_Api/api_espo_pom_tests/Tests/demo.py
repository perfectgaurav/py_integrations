# filename: api_get_validation.py
import asyncio
from playwright.async_api import async_playwright

# Replace with your API URL
API_URL = "https://jsonplaceholder.typicode.com/posts/1"

async def validate_get_request(url):
    async with async_playwright() as p:
        # Use Chromium just for network requests
        browser = await p.chromium.launch()
        context = await browser.new_context()
        page = await context.new_page()

        # Perform GET request
        response = await page.request.get(url)

        # Basic validation
        print(f"Status Code: {response.status}")
        if response.status == 200:
            print("GET request successful ✅")
        else:
            print("GET request failed ❌")

        # Validate JSON response (optional)
        try:
            data = await response.json()
            print("Response JSON:")
            print(data)
        except Exception as e:
            print("Response is not JSON:", e)

        # Close browser
        await browser.close()

if __name__ == "__main__":
    asyncio.run(validate_get_request(API_URL))
