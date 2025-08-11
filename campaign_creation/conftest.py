import pytest
from playwright.sync_api import sync_playwright
from login import LoginHelper
import pytest
import os
os.environ["PWDEBUG"] = "1"

import sys
import os
sys.path.append(os.path.abspath(os.path.dirname(__file__)))


@pytest.fixture(scope="session")
def browser_context():
    # ✅ Start playwright manually
    playwright = sync_playwright().start()
    browser = playwright.chromium.launch(headless=False,channel="chrome")
    context = browser.new_context()
    page = context.new_page()

  
  # ✅ Do login only once and keep page open
    login_page = LoginHelper(page)
    login_page.login("priya.yadav+1@silverpush.co", "vX501f1aZkuzhxiLuoUe")  

    

    yield page
    browser.close()
    playwright.stop()
