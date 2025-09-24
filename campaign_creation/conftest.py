
# conftest.py
import pytest
from playwright.sync_api import sync_playwright
from login import LoginHelper
from env_config import ENVIRONMENTS
import os
import sys
sys.path.append(os.path.abspath(os.path.dirname(__file__)))

@pytest.fixture(scope="session")
def browser_context():
    # ask user to select environment
    print("\nSelect environment:")
    for k, v in ENVIRONMENTS.items():
        print(f"{k}: {v['name']}")

    env_key = input("Enter number of environment: ").strip()
    while env_key not in ENVIRONMENTS:
        env_key = input("Invalid choice. Enter again: ").strip()

    # start playwright
    playwright = sync_playwright().start()
    browser = playwright.chromium.launch(headless=False, channel="chrome")
    context = browser.new_context()
    page = context.new_page()
    page.selected_env = ENVIRONMENTS[env_key]  # store selected env in page object
    google_page = LoginHelper(page) 
    google_page.GoogleLogin("priya.yadav@silverpush.co", "Silverpush@12345")
   
    login_helper = LoginHelper(page)
    login_helper.login(env_key)

    yield page

    browser.close()
    playwright.stop()

@pytest.fixture
def page(browser_context):
    # open a new tab per test
    new_page = browser_context.context.new_page()
    yield new_page
    new_page.close()
