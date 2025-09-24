
from datetime import datetime, timedelta
import logging
import time
from datetime import datetime, timedelta
from go_live_locators import GoLiveLocators
import sys
import os
import pandas as pd
from excel_reader_golive import read_test_data
import openpyxl

sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))

# ✅ Correct path to your Excel data file
test_data = read_test_data("/Users/priyayadav/Downloads/Playwrite_Automation/ACM/campaign_creation/Budget & Creative Table Validations.xlsx")

today = datetime.today().strftime("%Y-%m-%d")

end_date = (datetime.today() + timedelta(days=30)).strftime("%Y-%m-%d")

def split_date_range(page, start_date_str, end_date_str, n_groups):
    start_date = datetime.strptime(start_date_str, "%Y-%m-%d")
    end_date = datetime.strptime(end_date_str, "%Y-%m-%d")
    total_days = (end_date - start_date).days + 1

    days_per_group = total_days // n_groups
    remainder = total_days % n_groups

    # Add more budget rows if needed
    if n_groups > 2:
        for i in range(n_groups - 2):
            try:
                page.click("//button[@data-tooltip='Add']")
                page.wait_for_timeout(500)  # Slight wait to let new row load
                print(f"✅ Clicked '+' to add row {i+3}")
            except Exception as e:
                print(f"⚠️ Failed to click '+' for row {i+3}: {e}")

    date_ranges = []
    current_start = start_date

    for i in range(n_groups):
        extra_day = 1 if i < remainder else 0
        current_end = current_start + timedelta(days=days_per_group - 1 + extra_day)
        date_ranges.append((
            current_start.strftime("%Y-%m-%d"),
            current_end.strftime("%Y-%m-%d")
        ))
        current_start = current_end + timedelta(days=1)

    return date_ranges



def set_date_via_js(page, xpath, date_str, description):
    try:
        page.evaluate(
            """([xpath, value]) => {
                const el = document.evaluate(xpath, document, null, XPathResult.FIRST_ORDERED_NODE_TYPE, null).singleNodeValue;
                if (el) {
                    el.value = value;
                    el.dispatchEvent(new Event('input', { bubbles: true }));
                    el.dispatchEvent(new Event('change', { bubbles: true }));
                }
            }""",
            [xpath, date_str],
        )
        print(f"✅ Set {description}: {date_str}")
    except Exception as e:
        print(f"⚠️ Failed to set {description}: {e}")

def go_to_golive_setup(browser_context):
    """
    Navigate to the Go Live setup page for the environment chosen at session start.
    """
    page = browser_context
    env = page.selected_env   # environment selected during login
    base_url = env["base_url"]

    full_url = f"{base_url}/go-live/setup"
    logger.info(f"Navigating to: {full_url}")
    page.goto(full_url)
    page.wait_for_load_state("networkidle")
    return page

def click_date_icon_and_select(page, icon_xpath, date_xpath_template, date_str, description):
    try:
        date_obj = datetime.strptime(date_str, "%Y-%m-%d")  # Assuming format is "2025-08-02"
        day = str(date_obj.day)

        page.click(icon_xpath)
        page.wait_for_timeout(500)  # Allow calendar to open

        day_xpath = date_xpath_template.format(day)
        page.click(day_xpath)
        logger.info("✅ Selected %s: %s", description, date_str)
    except Exception as e:
        logger.warning("⚠️ Failed to select %s (%s): %s", description, date_str, e)



def fill_budget_rows(page, date_ranges, total_budget):
    num_groups = len(date_ranges)
    budget_per_group = round(total_budget / num_groups, 2)

    for i, (start, end) in enumerate(date_ranges):
        row_index = i + 1  # XPath is 1-indexed

        # --- Budget Group ---
        try:
            group_xpath = f"(//input[@placeholder='Enter Budget Group'])[{row_index}]"
            page.click(group_xpath, force=True)
            page.fill(group_xpath, f"Budget Group{row_index}", force=True)
            print(f"✅ Set Budget Group for row {row_index} to Budget Group{row_index}")
        except Exception as e:
            print(f"⚠️ Failed to set Budget Group for row {row_index}: {e}")

        # --- Budget ---
        try:
            budget_xpath = f"(//input[@placeholder='Enter Budget'])[{row_index}]"
            page.fill(budget_xpath, str(budget_per_group), force=True)
            print(f"✅ Set Budget for row {row_index} to {budget_per_group}")
        except Exception as e:
            print(f"⚠️ Failed to set Budget for row {row_index}: {e}")



def select_buying_type_and_fill_net_value(page, buying_type, cpm_value,n_groups):
    try:
        # 1. Click dropdown
        page.click("//button[contains(@class,'dropdown-toggle') and contains(., 'CPM')]")

        # 2. Click the required option like CPM, CPC, etc.
        page.click(f"//li[normalize-space(text())='{buying_type}']")
        print(f"✅ Selected Buying Type: {buying_type}")

        # 3. Wait for the placeholder to update
        placeholder = f"Enter {buying_type}"
        # 4. Fill Net Buying Type Value in the first visible row (you can loop if needed)
        for i in range(1, n_groups + 1):
            try:
                page.fill(f"(//input[@placeholder='{placeholder}'])[{i}]", str(cpm_value))
                print(f"✅ Set Net CPM for row {i} to {cpm_value}")
            except Exception as e:
                print(f"⚠️ Failed to set Net CPM for row {i}: {e}")

        
        
        print(f"✅ Entered Net {buying_type} value: {cpm_value}")

    except Exception as e:
        print(f"❌ Error in selecting Buying Type or filling Net Value: {e}")









# Configure logger
logging.basicConfig(level=logging.INFO, format="%(asctime)s - %(levelname)s - %(message)s")
logger = logging.getLogger(__name__)






# Helper to run each action safely
def safe_click(page, locator, description):
    try:
        page.wait_for_selector(locator, timeout=5000)
        page.click(locator, force=True)
        print(f"✅ Clicked: {description}")
    except Exception as e:
        print(f"⚠️ Failed to click {description}: {e}")


def safe_fill(page, locator, value, description):
    try:
        page.fill(locator, value, force=True)
        print(f"✅ Filled {description} with {value}")
    except Exception as e:
        print(f"⚠️ Failed to fill {description}: {e}")


def safe_press(page, key, description):
    try:
        page.keyboard.press(key)
        print(f"✅ Pressed: {key} ({description})")
    except Exception as e:
        print(f"⚠️ Failed to press {key}: {e}")

def geo_type_selection(page, geo_type):
    try:
        # Click dropdown to open geo options
        page.click("//button[normalize-space()='Campaign Wise']")
        
        # Select the geo type
        page.click(f"//button[normalize-space()='{geo_type}']")
        print(f"✅ Selected Geo Type: {geo_type}")
    
# Click dropdown to open geo options
        
        if geo_type == "Campaign Wise":
            # Click on 'Campaign Wise' button
            page.click("//button[normalize-space()='Campaign Wise']")
            
            # Confirm the radio label (optional)
            page.click("//label[normalize-space()='Campaign Wise']")
            
            # Click "Add Geography"
            page.click("//div[normalize-space(text())='Add Geography']")
            
            # Type country
            page.fill("//input[@placeholder='Type a region (e.g., Newyork, United States)']", "India")
            page.wait_for_timeout(1000)  # Wait for suggestions to load
            
            # Click on the first matching country (India)
            page.click("(//div[@id='geoModal']//i[contains(@class,'svg right-icon')])[1]")
            
            # Click Done
            page.click("//button[normalize-space()='Done']")
            
            # Click Apply
            page.click("//button[normalize-space()='Apply']")

        elif geo_type == "Creative Wise":
            # Nothing else to do, selection is done above
            print("Creative Wise selected — no further geography action.")
        else:
            raise ValueError(f"Unknown Geo Type in Excel: {geo_type}")

    except Exception as e:
        print(f"⚠️ Failed to select Geo Type {geo_type}: {e}")




def add_creative_rows_and_assign_budget_groups(page, data):
    count = int(data.get("BUDGET COUNT"))

    # Add extra creative rows if needed
    for i in range(count - 1):  # First row is already present
        page.click("//button[contains(@class,'i-btn') and contains(@class,'primary') and contains(@class,'t-left')]")
        page.wait_for_timeout(500)  # wait for row to render

    # Select Budget Groups in each creative row 
    for i in range(count):
        budget_group_label = f"BUDGET GROUP{i + 1}"
        dropdown_xpath = f"(//select[@formcontrolname='creativeGroup'])[{i + 1}]"
        
        try:
            page.select_option(dropdown_xpath, label=budget_group_label)
            print(f"✅ Assigned {budget_group_label} to row {i + 1}")
        except Exception as e:
            print(f"❌ Failed to assign {budget_group_label} to row {i + 1}: {e}")

 # Helper function to tick a checkbox if not already checked
def split_date_range_for_creative(start_date_str, end_date_str, n_groups):
    start_date = datetime.strptime(start_date_str, "%Y-%m-%d")
    end_date = datetime.strptime(end_date_str, "%Y-%m-%d")
    total_days = (end_date - start_date).days + 1

    days_per_group = total_days // n_groups
    remainder = total_days % n_groups

    date_ranges = []
    current_start = start_date

    for i in range(n_groups):
        extra_day = 1 if i < remainder else 0
        current_end = current_start + timedelta(days=days_per_group - 1 + extra_day)
        date_ranges.append((
            current_start.strftime("%Y-%m-%d"),
            current_end.strftime("%Y-%m-%d")
        ))
        current_start = current_end + timedelta(days=1)

    return date_ranges

def set_creative_flight_dates_split(page, n_groups):

    date_ranges = split_date_range_for_creative(today, end_date, n_groups)
    for i, (start, end) in enumerate(date_ranges):
        start_date_xpath = f"(//input[@formcontrolname='startDate'])[{i + 1}]"
        end_date_xpath = f"(//input[@formcontrolname='endDate'])[{i + 1}]"

        set_date_via_js(page, start_date_xpath, start, f"Creative Start Date Row {i + 1}")
        set_date_via_js(page, end_date_xpath, end, f"Creative End Date Row {i + 1}")

def fill_creative_section_auto(page, ad_format_label, duration_value, yt_urls=None, max_count=None):
    """
    yt_urls: list of YouTube URLs. Index 0 used for row 1, etc.
             If shorter than rows, extra rows won't get YT URLs.
    max_count: if given, stop after filling this many rows even if more rows exist.
    """
    if yt_urls is None:
        yt_urls = ["https://www.youtube.com/watch?v=3P7EVPGau0I&list=RD3P7EVPGau0I&start_radio=1","https://www.youtube.com/watch?v=ZHzTI5YCksY&list=RDZHzTI5YCksY&start_radio=1","https://www.youtube.com/watch?v=OLphjhpcMpM&list=RDOLphjhpcMpM&start_radio=1", "https://www.youtube.com/watch?v=YuepsTaJMOc&list=RDYuepsTaJMOc&start_radio=1"]  # default empty list

    index = 1
    while True:
        # --- exit conditions ---
        file_input_locator = page.locator(GoLiveLocators.CREATIVE_FILE_NAME_INPUT.format(index))
        if file_input_locator.count() == 0:
            print(f"✅ No more creative rows found at index {index}. Exiting loop.")
            break
        if max_count and index > max_count:
            print(f"✅ Reached max_count={max_count}. Stopping loop.")
            break

        # --- Ad Format ---
        try:
            page.select_option(GoLiveLocators.CREATIVE_AD_FORMAT_DROPDOWN.format(index), label=ad_format_label)
            print(f"✅ Selected Ad Format for row {index}")
        except Exception as e:
            print(f"⚠️ Failed to select Ad Format for row {index}: {e}")

        # --- Duration ---
        try:
            page.fill(GoLiveLocators.CREATIVE_DURATION_INPUT.format(index), duration_value)
            print(f"✅ Set Duration for row {index} to 10")
        except Exception as e:
            print(f"⚠️ Failed to set Duration for row {index}: {e}")

        # --- File Name ---
        try:
            file_name = f"creative_file_{index}"
            page.fill(GoLiveLocators.CREATIVE_FILE_NAME_INPUT.format(index), file_name)
            print(f"✅ Set File Name for row {index} to {file_name}")
        except Exception as e:
            print(f"⚠️ Failed to set File Name for row {index}: {e}")

        # --- YouTube URL ---
        try:
            if index <= len(yt_urls):  # pick from array if present
                yt_url = yt_urls[index - 1]
                page.fill(GoLiveLocators.CREATIVE_YT_URL_INPUT.format(index), yt_url)
                print(f"✅ Set YT URL for row {index} to {yt_url}")
            else:
                print(f"ℹ️ No YT URL provided for row {index}, skipping")
        except Exception as e:
            print(f"⚠️ Failed to set YT URL for row {index}: {e}")

        index += 1


def fill_creative_details_section(page, landing_urls=None, max_count=None):
    """
    landing_urls: list of Landing Page URLs. Index 0 used for row 1, etc.
    max_count: if given, stop after filling this many rows.
    """
    if landing_urls is None:
        landing_urls = ["https://Nykaa.com","https://amazon.in","https://flipkart.com","https://myntra.com"]  # default URL

    index = 1
    while True:
        try:
            if max_count and index > max_count:
                print(f"✅ Reached max_count={max_count}. Stopping loop.")
                break

            headline_xpath = GoLiveLocators.CREATIVE_HEADLINE_INPUT.format(index)
            cta_xpath = GoLiveLocators.CREATIVE_CTA_INPUT.format(index)
            companion_xpath = GoLiveLocators.CREATIVE_COMPANION_BANNER_INPUT.format(index)
            landing_xpath = GoLiveLocators.CREATIVE_LANDING_PAGE_URL_INPUT.format(index)

            page.fill(headline_xpath, f"Headline {index}")
            page.fill(cta_xpath, f"CTA {index}")

            # Companion banner optional
            # page.fill(companion_xpath, f"https://example.com/banner{index}")

            # Landing page pick from array if present
            if index <= len(landing_urls):
                landing_url = landing_urls[index - 1]
                page.fill(landing_xpath, landing_url)
                print(f"✅ Set Landing Page URL for row {index} to {landing_url}")
            else:
                print(f"ℹ️ No Landing Page URL provided for row {index}, skipping")

            print(f"✅ Filled creative details for row {index}")
            index += 1
        except Exception:
            print(f"⏹️ No more Creative Details rows found after row {index - 1}")
            break

def cmd_arrow_up(page):
    time.sleep(0.3)
    page.keyboard.press("ArrowUp")
    time.sleep(0.3)
    page.keyboard.press("ArrowUp")
    time.sleep(0.3)
    page.keyboard.press("ArrowUp")
    time.sleep(0.3)
    page.keyboard.press("ArrowUp")
    

def fill_google_sheet_from_excel_in_new_tab(context, excel_path, sheet_name="ContexData"):


    df = pd.read_excel(excel_path, sheet_name=sheet_name)
    df = df[["Tactics", "Broad Triggers", "Triggers"]].dropna(how="all")

    # Wait for Google Sheet tab
    new_page = context.wait_for_event("page")
    new_page.wait_for_load_state("domcontentloaded")
    
    def fill_column(values):
        """Helper to fill one Google Sheet column vertically"""
        # Go to starting cell (like "C2", "D2", etc.)
        # Go to C2 first
    

    def fill_column(values):
        time.sleep(0.3)
        new_page.keyboard.press("ArrowRight")
        time.sleep(0.3)  # from header row to row2
        new_page.keyboard.press("ArrowDown") # move to column C
        for v in values:
            if pd.notna(v):
                new_page.keyboard.type(str(v))
            new_page.keyboard.press("ArrowDown")   # ✅ move down
            time.sleep(0.3)

    # ✅ Fill Tactics in column C
    fill_column(df["Tactics"].tolist())
    print("✅ Filled Tactics in column C")

    # ✅ Move to column D row2
    time.sleep(0.3)
    cmd_arrow_up(new_page)  # go back to row2        # go to D
    fill_column(df["Broad Triggers"].tolist())
    print("✅ Filled Broad Triggers in column D")

    # ✅ Move to column E row2
    time.sleep(0.3)
    cmd_arrow_up(new_page) 
    fill_column(df["Triggers"].tolist())
    print("✅ Filled Triggers in column E")
    
    new_page.keyboard.press("Meta+S")  # Cmd+S to save
    time.sleep(2)
    main_page = context.pages[0] 
    main_page.bring_to_front()  
    return main_page
