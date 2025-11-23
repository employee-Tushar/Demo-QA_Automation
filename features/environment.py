from selenium import webdriver
from selenium.webdriver.chrome.service import Service
from webdriver_manager.chrome import ChromeDriverManager

BASE_URL = "https://demoqa.com"

def before_all(context):
    context.driver = webdriver.Chrome(service=Service(ChromeDriverManager().install()))
    context.driver.maximize_window()

def before_scenario(context, scenario):
    context.driver.get(BASE_URL)

def after_all(context):
    context.driver.quit()
