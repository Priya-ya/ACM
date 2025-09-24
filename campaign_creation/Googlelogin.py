import asyncio
from playwright.async_api import async_playwright

async def save_google_login_state():
    async with async_playwright() as p:
        browser = await p.chromium.launch(headless=False)
        context = await browser.new_context()

        page = await context.new_page()
        await page.goto("https://accounts.google.com")

        input("👉 Please login manually, then press Enter...")

        await context.storage_state(path="google_login_state.json")
        await browser.close()

if __name__ == "__main__":
    asyncio.run(save_google_login_state())
