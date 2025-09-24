# Repo_Util/login.py
import time
import logging
from playwright.sync_api import Page
from env_config import ENVIRONMENTS

logger = logging.getLogger(__name__)

class LoginHelper:
    def __init__(self, page: Page):
        self.page = page

    def login(self, env_key: str):
        """Login using environment key ('1','2','3','4')"""
        config = ENVIRONMENTS[env_key]

        logger.info(f"Opening login page for {config['name']}…")
        self.page.goto(config["url"], timeout=60000)

        logger.info("Filling email and password…")
        self.page.locator(config["email_xpath"]).fill(config["email"])
        self.page.locator(config["password_xpath"]).fill(config["password"])

        logger.info("Clicking Login button…")
        self.page.locator("//button[normalize-space()='Login']").click()

        time.sleep(2)
        logger.info(f"✅ Login complete for {config['name']}")


    def GoogleLogin(self, email: str, password: str):
            self.page.goto("https://accounts.google.com/signin", timeout=60000)

            # Enter email
            self.page.fill("input[type='email']", email)
            self.page.click("button:has-text('Next')")
            self.page.wait_for_timeout(2000)

            # Enter password
            self.page.fill("input[type='password']", password)
            self.page.click("button:has-text('Next')")

            # Wait for successful login (e.g. Google Sheets homepage or account page)
            self.page.wait_for_load_state("networkidle")
            
            print("✅ Google Login Successful")
