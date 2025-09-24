import pytest
import logging
import time
from go_live_locators import GoLiveLocators
from util import *


@pytest.mark.parametrize("data", test_data)
def test_golive_campaignSetup_flow(browser_context, data):
   # logger.info("🚀 Starting test for campaign: %s", data["Campaign Name"])
    page = browser_context
    go_to_golive_setup(page)

    safe_fill(page, GoLiveLocators.CAMPAIGN_NAME, data["Campaign Name"], "Campaign Name")
    safe_click(page, GoLiveLocators.IO_NUMBER, "IO Number")
    safe_fill(page, GoLiveLocators.IO_NUMBER, str(data["IO Number"]), "IO Number")

    # --- Country ---
    safe_click(page, GoLiveLocators.SELECT_COUNTRY_BUTTON, "Select Country button")
    time.sleep(0.5)
    safe_click(page, GoLiveLocators.SEARCH_COUNTRY, "Country search")
    # use type instead of fill
    page.locator(GoLiveLocators.SEARCH_COUNTRY).clear()
    page.locator(GoLiveLocators.SEARCH_COUNTRY).type(data["Country"], delay=50)
    time.sleep(0.5)
    safe_click(page, GoLiveLocators.SELECT_COUNTRY_ITEM, "Select Country item")

    # --- Agency ---
    safe_click(page, GoLiveLocators.SELECT_AGENCY_BUTTON, "Select Agency button")
    time.sleep(0.5)
    page.locator(GoLiveLocators.SEARCH_AGENCY).click()
    page.locator(GoLiveLocators.SEARCH_AGENCY).type(data["Agency"], delay=50)
    time.sleep(0.5)
    safe_click(page, GoLiveLocators.SELECT_AGENCY_ITEM, "Select Agency item")

    # --- Brand ---
    safe_click(page, GoLiveLocators.BRAND_BTN, "Select Brand button")
    time.sleep(0.5)
    page.locator(GoLiveLocators.SEARCH_BRAND).click()
    page.locator(GoLiveLocators.SEARCH_BRAND).type(data["Brand"], delay=50)
    time.sleep(1)   
    page.evaluate("window.scrollBy(0, 150)")

    safe_click(page, GoLiveLocators.SELECT_BRAND_ITEM, "Select Brand item")

    # --- Sales Responsible ---
    safe_click(page, GoLiveLocators.SALES_RESPONSIBLE_BUTTON, "Sales Responsible button")
    time.sleep(0.5)
    page.locator(GoLiveLocators.SALES_RESPONSIBLE_INPUT).clear()
    page.locator(GoLiveLocators.SALES_RESPONSIBLE_INPUT).type(data["Sales Responsible"], delay=50)
    time.sleep(0.5)
    safe_click(page, GoLiveLocators.SALES_RESPONSIBLE_ITEM, "Select Sales Responsible item")

    # --- Campaign Category ---
    # safe_click(page, GoLiveLocators.SELECT_CATEGORY_BUTTON, "Select Campaign Category button")
    # time.sleep(0.5)
    # page.locator(GoLiveLocators.CATEGORY_INPUT).clear()
    # page.locator(GoLiveLocators.CATEGORY_INPUT).type(data["Campaign Category"], delay=50)
    # time.sleep(0.5)
    # safe_click(page, GoLiveLocators.SELECT_CATEGORY_ITEM, "Select Campaign Category item")

    # --- Campaign Objective ---
    safe_click(page, GoLiveLocators.SEARCH_OBJECTIVE, "Campaign Objective")
    time.sleep(0.5)
    page.locator(GoLiveLocators.SEARCH_OBJECTIVE).clear()
    page.locator(GoLiveLocators.SEARCH_OBJECTIVE).type(data["Campaign Objective"], delay=50)

    time.sleep(0.5)

    safe_fill(page, GoLiveLocators.OPPORTUNITY_ID, str(data["Opportunity ID"]), "Opportunity ID")
    safe_fill(page, GoLiveLocators.TASK_URL, data["Task URL"], "Task URL")

    # Click and set Campaign Start Date
    safe_click(page, GoLiveLocators.START_DATE_ICON, "Start Date Icon")
    set_date_via_js(page,"(//input[contains(@placeholder,'DD/MM/YYYY')])[1]", today, "Start Date")
    safe_click(page, GoLiveLocators.END_DATE_ICON, "End Date Icon")
    set_date_via_js(page,"(//input[contains(@placeholder,'DD/MM/YYYY')])[2]",end_date, "End Date")


#     # # --- Financial Details ---
    currency_type = data["CURRENCY TYPE"]
    safe_click(page, GoLiveLocators.CURRENCY_TYPE, "CURRENCY TYPE")
    safe_fill(page, GoLiveLocators.CURRENCY_TYPE, currency_type, "CURRENCY TYPE")
    safe_press(page, GoLiveLocators.CURRENCY_TYPE, "Enter")
    safe_click(page, "//li[normalize-space()= 'INR']", "selct currency type")
    safe_click(page, GoLiveLocators.FINANCIAL_DETAILS, "Enter")


    safe_click(page, GoLiveLocators.FINANCIAL_CAMPAIGN_BUDGET, "Campaign budget")   
    safe_fill(page, GoLiveLocators.FINANCIAL_CAMPAIGN_BUDGET, str(data["Value"]), "Campaign budget")
    safe_press(page, GoLiveLocators.FINANCIAL_CAMPAIGN_BUDGET, "Enter")

    safe_click(page, GoLiveLocators.BUYING_TYPE_VALUE, "Campaign BUYING TYPE VALUE")   
    safe_fill(page, GoLiveLocators.BUYING_TYPE_VALUE, str(data["BUYING TYPE VALUE"]), " Campaign BUYING TYPE VALUE")
    safe_press(page, GoLiveLocators.BUYING_TYPE_VALUE, "Enter")
    
    # Check if budget count is greater than 1 before toggling
    if int(data.get("BUDGET COUNT", 0)) > 1:
        safe_click(page, GoLiveLocators.FINANCIAL_SPLIT_TOGGLE, "Split Budget Toggle")
    else:
        logger.info("Skipping Financial Split Toggle (BUDGET COUNT ≤ 1)")


    

    n_groups = int(data.get("BUDGET COUNT"))
# Or take this from Excel/input
    date_ranges = split_date_range(page, today, end_date, n_groups)  
    print("📅 Date Ranges Generated:", date_ranges)


    for idx, (start, end) in enumerate(date_ranges):
        xpath_start = f"(//input[contains(@placeholder,'Start Date')])[{idx+1}]"
        xpath_end = f"(//input[contains(@placeholder,'End Date')])[{idx+1}]"

        page.click(xpath_start)
        set_date_via_js(page, xpath_start, start, f"Budget Group {idx+1} Start Date")

        page.click(xpath_end)
        set_date_via_js(page, xpath_end, end, f"Budget Group {idx+1} End Date")


    total_budget = int(data.get("Value"))
    
    fill_budget_rows(page, date_ranges, total_budget)

  
    n_groups = len(date_ranges)       # or from earlier logic

    buying_type = data["buying_type"]      # e.g., "CPC", "CPV"
    net_value = data["BUYING TYPE VALUE"]          # e.g., "5.00"
  
    select_buying_type_and_fill_net_value(page, buying_type, net_value,n_groups)

    
    # safe_click(page, GoLiveLocators.Select_Age, "Select Age Option")
    # safe_click(page, GoLiveLocators.Select_Device, "Select Device Option")
    # safe_click(page, GoLiveLocators.Select_Gender, "Select Gender Option")

    
    geo_type = data["Geo_Type"]
    
    # Click on dropdown
    geo_type_selection(page, geo_type)

#     time.sleep(2)  # Wait for dropdown to settle
#    # safe_click(page, GoLiveLocators.Next_Button_To_Creative, "clicking next button to creative")
 #   safe_click(page, GoLiveLocators.SAVE_DRAFT_BUTTON, "clicking Save Draft button")
    time.sleep(1)
#     logging.info("Navigating to Creative Specifications tab")

    # ✅ Click on the "Creative Specifications" tab
    safe_click(page, GoLiveLocators.Creative_Specifications_tab, "Select Creative_Specifications_tab")
    time.sleep(2)
    # Wait for Creative section to render
    creative_add_btn = page.locator("//button[contains(@class,'i-btn') and contains(@class,'primary') and contains(@class,'t-left')]")
    creative_add_btn.wait_for(state="visible", timeout=10000)

    add_creative_rows_and_assign_budget_groups(page, data)
    creative_row_count = int(data.get("BUDGET COUNT") ) # From Excel
    set_creative_flight_dates_split(page, creative_row_count)
    fill_creative_section_auto(page, "Shorts", "10") ##  if Nskip then primary kpi should be VCR ## if Bumper then duration should be 6
    fill_creative_details_section(page)
  
# Primary KPI
    safe_click(page, GoLiveLocators.PRIMARY_KPI_DROPDOWN, "Select Primary KPI tab")
    time.sleep(1)
    page.select_option(GoLiveLocators.PRIMARY_KPI_DROPDOWN, value="VTR")
    time.sleep(1)
    safe_fill(page, GoLiveLocators.PRIMARY_KPI_PERCENTAGE, "10", "Primary KPI Percentage")
    time.sleep(1)

    safe_click(page, GoLiveLocators.contextual_tab, "Select Contextual Triggers tab")
    safe_click(page, GoLiveLocators.CONTEXTUAL_SHEET, "Go to Contextual Sheet")
    time.sleep(1)
    # ✅ Open Contextual Sheet tab and fill with Excel
    excel_path = "/Users/priyayadav/Downloads/Playwrite_Automation/ACM/campaign_creation/contextSheet.xlsx"
   
    fill_google_sheet_from_excel_in_new_tab(page.context, excel_path, sheet_name="ContexData")
    safe_click(page, GoLiveLocators.SYCN_SHEET_BUTTON, "Click Sync Sheet button")
    time.sleep(2)
    safe_click(page, "//button[normalize-space()='Select primary tactic (P0)']", "Select primary tactic (P0)")
    time.sleep(0.2)
    safe_click(page, "(//input[@type='checkbox'])[1]", "Click Sync Sheet button")
    time.sleep(0.2)
    safe_click(page, "//button[normalize-space()='Save']", "Click Save button")

    time.sleep(2)
    logging.info("✅ Contextual Sheet synced successfully")

    
    page.click(GoLiveLocators.SAVE_DRAFT_BUTTON)
    time.sleep(2)
    page.wait_for_load_state("networkidle")
    logging.info("Clicking Save Draft button")



