import logging
from playwright.sync_api import Page, expect

# Configure logger (you can configure this globally in conftest.py too)
logger = logging.getLogger(__name__)
logger.setLevel(logging.INFO)

# Optional: File handler or console handler
console_handler = logging.StreamHandler()
formatter = logging.Formatter('[%(levelname)s] %(asctime)s - %(message)s')
console_handler.setFormatter(formatter)
logger.addHandler(console_handler)


class LoginHelper:
    def __init__(self, page: Page):
        self.page = page

    def login(self, email: str, password: str):
        logger.info("Opening login page...")
        self.page.goto("https://st-acm.silverpush.co/login")

        logger.info("Filling email and password...")
        self.page.locator("//input[@placeholder='Email Address']").fill(email)
        self.page.locator("//input[@placeholder='Password']").fill(password)

        logger.info("Clicking Login button...")
        self.page.locator("//button[normalize-space()='Login']").click()

        # Verify profile name
        profile_heading = self.page.locator("//h2[normalize-space()='Go Lives']")
        expect(profile_heading).to_be_visible(timeout=5000)
        profile_text = profile_heading.inner_text()

        logger.info(f"Profile message after login: {profile_text}")
