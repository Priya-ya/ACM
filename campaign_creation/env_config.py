# env_config.py
ENVIRONMENTS = {
    "1": {
        "name": "ACM Managed STG",
        "base_url": "https://st-acm.silverpush.co",
        "url": "https://st-acm.silverpush.co/login",
        "email_xpath": "//input[@placeholder='Email Address']",
        "password_xpath": "//input[@placeholder='Password']",
        "email": "priya.yadav+1@silverpush.co",
        "password": "vX501f1aZkuzhxiLuoUe",
        "goLiveId":  "GLMY571658"
    },
    "2": {
        "name": "ACM Managed PROD",
        "base_url": "https://acm.silverpush.co",
        "url": "https://acm.silverpush.co/login",
        "email_xpath": "//input[@placeholder='Email Address']",
        "password_xpath": "//input[@placeholder='Password']",
        "email": "priya.yadav+1@silverpush.co",
        "password": "vX501f1aZkuzhxiLuoUe",
        "goLiveId":  "GLMY571658"
    },
    "3": {
        "name": "ACM-SS STG",
        "base_url": "https://stg-acmss.silverpush.co",
        "url": "https://stg-acmss.silverpush.co/um/login",
        "email_xpath": '//input[@placeholder="Enter your registered email"]',
        "password_xpath": '//input[@placeholder="Enter your password"]',
        "email": "cs_lakme@yopmail.com",
        "password": "Test@123",
        "goLiveId":  "GLMY571658"
    },
    "4": {
        "name": "ACM-SS PROD",
        "base_url": "https://acmss.silverpush.co",
        "url": "https://acmss.silverpush.co/um/login",
        "email_xpath": '//input[@placeholder="Enter your registered email"]',
        "password_xpath": '//input[@placeholder="Enter your password"]',
        "email": "ssproduser@example.com",
        "password": "ssprodpassword",
        "goLiveId":  "GLMY571658"
    },
}
