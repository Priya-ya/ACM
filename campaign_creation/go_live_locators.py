class GoLiveLocators:
    CREATE_NEW_BTN = "//button[normalize-space()='Create New']"
 

    # Timeline
    START_DATE_ICON = "(//input[@type='date' and contains(@placeholder, 'DD/MM/YYYY')])[1]"
    END_DATE_ICON = "(//input[@type='date' and contains(@placeholder, 'DD/MM/YYYY')])[2]"
    START_DATE_CELL = "//div[contains(@class,'calendar') or contains(@class,'datepicker')]//td[not(contains(@class, 'disabled'))]//div[text()='{}']"
    END_DATE_CELL = "//div[contains(@class,'calendar') or contains(@class,'datepicker')]//td[not(contains(@class, 'disabled'))]//div[text()='{}']"
    start_selector = "input[formcontrolname='start_date']"
    end_selector = "input[formcontrolname='end_date']"


# go_live_locators.py
    

    SELECT_COUNTRY_ITEM = "//div[@id='countryServing']//ul[@class='nav']//li" 
    SELECT_AGENCY_ITEM = "//button[normalize-space()='Select agency']/following-sibling::div//li"
    SELECT_BRAND_ITEM = "//button[normalize-space()='Select brand']/following-sibling::div//li"
    SELECT_CATEGORY_ITEM = "//div[@id='product_category']//ul[@class='nav']//li"

    CREATE_GO_LIVE = "//span[normalize-space()='Create Go Live']"
    CAMPAIGN_NAME = "//label[contains(text(),'Campaign')]/following-sibling::input"
    IO_NUMBER = "//input[@placeholder='Enter IO number']"
    
    SELECT_COUNTRY_BUTTON = "//button[contains(text(),'Select country')]"
    SEARCH_COUNTRY = "//div[@id='countryServing']//div[@class='is-search']//input"

    SELECT_AGENCY_BUTTON = "//button[normalize-space()='Select agency']"
    SEARCH_AGENCY = '//input[@placeholder="Search Agency Name"]'

    SEARCH_BRAND = "//input[@placeholder='Search Brand']"
    BRAND_BTN = '//button[normalize-space()="Select brand"]'

    SALES_RESPONSIBLE_BUTTON = "//button[normalize-space()='Select Sales POC']"
    SALES_RESPONSIBLE_INPUT = "//input[@placeholder='Search Sales(POC)']"
    SALES_RESPONSIBLE_ITEM = "//div[@id='salesResponsible']//ul[@class='nav']//li"

    SELECT_CATEGORY_BUTTON = "//button[normalize-space()='Select Campaign Category']"
    CATEGORY_INPUT = "//input[@placeholder='Search Campaign Category']"
    

    SEARCH_OBJECTIVE = "//input[@placeholder='e.g. Awareness, Conversion']"

    OPPORTUNITY_ID = "//label[contains(text(),'Opportunity ID')]/following-sibling::input"
    TASK_URL = "//label[contains(text(),'Task URL')]/following-sibling::input"
    
    
    CALENDAR_DAY_TEMPLATE = "//td[not(contains(@class, 'disabled'))]/div[text()='{}']"

    FINANCIAL_CAMPAIGN_BUDGET = "//input[@type='number' and contains(@placeholder, 'Campaign budget value')]"
    CURRENCY_TYPE = "//input[@placeholder='Select Currency']"
    CURRENCY_TYPE_ITEM = "//li[normalize-space()='{}']"
    FINANCIAL_SPLIT_TOGGLE = "//label[contains(@class,'label-control')]//span[contains(@class,'switch-slider')]"
    FINANCIAL_DETAILS = "//h3[normalize-space()='Financial Details']"

    BUYING_TYPE_VALUE= "//input[@formcontrolname='buyingValue']"

    Select_Age = "//label[contains(., 'Age')]//label[@class='app-checkbox']"
    Select_Device = "//label[contains(., 'Device')]//label[@class='app-checkbox']"
    Select_Gender = "//label[contains(., 'Gender')]//label[@class='app-checkbox']"

    Campaign_wise_geo = "//button[normalize-space()='Campaign Wise']"
    Next_Button_To_Creative = "//button[normalize-space()='Next Step']"
    Creative_Specifications_tab = "//a[normalize-space()='Creative Specifications']"
    SAVE_DRAFT_BUTTON = "//button[contains(text(),'Save as Draft')]"
    DRAFT_SUCCESS_TOAST = "//div[@aria-label='Draft Saved Successfully!']"


     # Creative Section Table Row Inputs
    CREATIVE_AD_FORMAT_DROPDOWN = "(//select[@formcontrolname='creativeType'])[{}]"
    CREATIVE_DURATION_INPUT = "(//table//input[@placeholder='In sec'])[{}]"
    CREATIVE_FILE_NAME_INPUT = "(//table//input[@placeholder='Enter Creative File Name'])[{}]"
    CREATIVE_YT_URL_INPUT = "(//table//input[@placeholder='e.g. https://www.youtube.com/'])[{}]"

    CREATIVE_HEADLINE_INPUT = "(//input[@placeholder='Enter Headline'])[{}]"
    CREATIVE_CTA_INPUT = "(//input[@placeholder='Enter CTA'])[{}]"
    CREATIVE_COMPANION_BANNER_INPUT = "(//input[@formcontrolname='campBannerUrl'])[{}]"
    CREATIVE_LANDING_PAGE_URL_INPUT = "(//input[@formcontrolname='landingPage'])[{}]"


        # --- KPI Section ---
    PRIMARY_KPI_DROPDOWN = "//select[@formcontrolname='primary']"
    PRIMARY_KPI_PERCENTAGE = "//input[@formcontrolname='primaryPercent']"


    contextual_tab = "//div[@class='applet-head']/a[normalize-space()='Contextual Triggers']"
    CONTEXTUAL_SHEET = "//a[contains(@class,'btn') and contains(text(),'Go to context sheet')]"
    SYCN_SHEET_BUTTON = "(//button[normalize-space()='Sync'])[1]"


    
