from behave import given, when, then
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
import requests
import time

BASE_URL = "https://demoqa.com"

# Map page names to left menu labels
page_map = {
    "elements": "Elements",
    "checkbox": "Check Box",
    "dynamic properties": "Dynamic Properties",
    "forms": "Forms",
    "practice form": "Practice Form",
    "book store": "Book Store Application",
}

# Submenus that require parent expansion first
submenu_parent_map = {
    "practice form": "Forms",
    "book store": "Book Store Application",
}

# ----------------------------- Helper Functions -------------------------------
def click_left_menu_item(driver, menu_name):
    """
    Click a left menu item.
    Expand parent if submenu, else click top-level item.
    """
    wait = WebDriverWait(driver, 10)
    parent_name = submenu_parent_map.get(menu_name.lower(), None)

    if parent_name:
        try:
            parent = wait.until(
                EC.element_to_be_clickable((By.XPATH, f"//div[@class='header-text' and text()='{parent_name}']"))
            )
            driver.execute_script("arguments[0].scrollIntoView(true);", parent)
            parent.click()
            time.sleep(0.5)
        except:
            pass

    # Click target menu item
    try:
        item = wait.until(
            EC.element_to_be_clickable((By.XPATH, f"//span[@class='text' and text()='{menu_name}']"))
        )
    except:
        item = wait.until(
            EC.element_to_be_clickable((By.XPATH, f"//div[@class='header-text' and text()='{menu_name}']"))
        )

    driver.execute_script("arguments[0].scrollIntoView(true);", item)
    driver.execute_script("arguments[0].click();", item)
    time.sleep(0.5)

# ----------------------------- Navigation -------------------------------
@given('I navigate to "{page}" page')
def navigate_to_page(context, page):
    driver = context.driver
    wait = WebDriverWait(driver, 10)

    # Click dashboard tile first
    tile_map = {
        "checkbox": "Elements",
        "dynamic properties": "Elements",
        "forms": "Forms",
        "practice form": "Practice Form",
        "book store": "Book Store Application",
    }

    tile_name = tile_map.get(page.lower(), None)
    if tile_name:
        tile = wait.until(EC.element_to_be_clickable((By.XPATH, f"//h5[text()='{tile_name}']")))
        driver.execute_script("arguments[0].scrollIntoView(true);", tile)
        tile.click()
        wait.until(EC.presence_of_element_located((By.CSS_SELECTOR, ".left-pannel")))
        time.sleep(1)

    click_left_menu_item(driver, page_map[page.lower()])
    time.sleep(1)

# ----------------------------- Checkbox Section -------------------------------
@when("I expand all tree levels")
def expand_tree(context):
    wait = WebDriverWait(context.driver, 10)
    expand_all = wait.until(
        EC.element_to_be_clickable((By.CSS_SELECTOR, "button.rct-option-expand-all"))
    )
    expand_all.click()
    time.sleep(1)

@when("I select the main checkbox")
def select_main_checkbox(context):
    wait = WebDriverWait(context.driver, 10)
    main_checkbox = wait.until(EC.element_to_be_clickable((By.CSS_SELECTOR, "span.rct-checkbox")))
    main_checkbox.click()
    time.sleep(1)

@then("all nested checkboxes should be selected")
def verify_all_selected(context):
    checked = context.driver.find_elements(By.CSS_SELECTOR, "svg.rct-icon-check")
    assert len(checked) >= 14, f"❌ Expected all boxes checked, found {len(checked)}"
    print("✔ All nested checkboxes successfully selected!")

# ----------------------------- Dynamic Properties -------------------------------
@when("I wait for dynamic button to appear")
def wait_dynamic(context):
    wait = WebDriverWait(context.driver, 15)
    context.dynamic_btn = wait.until(
        EC.visibility_of_element_located((By.XPATH, "//button[text()='Visible After 5 Seconds']"))
    )

@then("I verify the color change")
def verify_color(context):
    wait = WebDriverWait(context.driver, 15)
    color_element = wait.until(EC.presence_of_element_located((By.ID, "colorChange")))
    time.sleep(6)
    color = color_element.value_of_css_property("color")
    valid_colors = ["220", "255", "(220, 53, 69)"]
    assert any(v in color for v in valid_colors), f"❌ Color did NOT change. Actual: {color}"
    print("✔ Dynamic color change verified!")

# ----------------------------- Forms Section -------------------------------

@given('I go to Practice Form')
def go_to_practice_form(context):
    click_left_menu_item(context.driver, "Practice Form")
    time.sleep(0.5)

@when('I click Submit without entering details')
def click_submit_empty(context):
    # Hide ad banner if present
    context.driver.execute_script("""
        var ad = document.getElementById('adplus-anchor');
        if(ad) { ad.style.display='none'; }
    """)
    submit_btn = context.driver.find_element(By.ID, "submit")
    context.driver.execute_script("arguments[0].scrollIntoView(true);", submit_btn)
    context.driver.execute_script("arguments[0].click();", submit_btn)
    time.sleep(0.5)

@then('I should see validation errors on required fields')
def validate_required_errors(context):
    driver = context.driver
    # Wait a bit for validation errors to appear
    time.sleep(1)
    errors = driver.find_elements(By.CSS_SELECTOR, ".field-error, .error-message, .form-control:invalid")
    assert len(errors) > 0, "❌ Expected validation errors but none found."
    print("✔ Mandatory field validation errors displayed!")

@when('I enter valid student details')
def enter_student_details(context):
    driver = context.driver
    driver.find_element(By.ID, "firstName").send_keys("Tushar")
    driver.find_element(By.ID, "lastName").send_keys("Automation")
    driver.find_element(By.ID, "userEmail").send_keys("tushar@mail.com")
    driver.find_element(By.XPATH, "//label[text()='Male']").click()
    driver.find_element(By.ID, "userNumber").send_keys("9999999999")
    time.sleep(0.5)

@when('I click Submit')
def click_submit(context):
    # Hide ad banner if present
    context.driver.execute_script("""
        var ad = document.getElementById('adplus-anchor');
        if(ad) { ad.style.display='none'; }
    """)
    submit_btn = context.driver.find_element(By.ID, "submit")
    context.driver.execute_script("arguments[0].scrollIntoView(true);", submit_btn)
    context.driver.execute_script("arguments[0].click();", submit_btn)
    time.sleep(1)

@then('I should see success message')
def validate_success(context):
    success = context.driver.find_elements(By.CSS_SELECTOR, "#example-modal-sizes-title-lg")
    assert len(success) > 0, "❌ Success message not displayed!"
    print("✔ Form submitted successfully!")

# ----------------------------- Book Store API Validation -------------------------------
@when("I capture book names from UI")
def capture_books(context):
    wait = WebDriverWait(context.driver, 10)
    time.sleep(2)
    book_rows = wait.until(EC.presence_of_all_elements_located((By.CSS_SELECTOR, ".rt-tr-group")))
    context.ui_books = []

    for row in book_rows:
        cols = row.find_elements(By.CSS_SELECTOR, ".rt-td")
        if len(cols) >= 4:
            title = cols[1].text.strip()
            author = cols[2].text.strip()
            publisher = cols[3].text.strip()
            # Skip empty rows
            if title or author or publisher:
                context.ui_books.append({
                    "title": title,
                    "author": author,
                    "publisher": publisher
                })

    assert len(context.ui_books) > 0, "❌ No books captured from UI."


@then("I validate UI book list with API")
def validate_books(context):
    response = requests.get("https://demoqa.com/BookStore/v1/Books").json()
    api_data = [{"title": b["title"], "author": b["author"], "publisher": b["publisher"]} for b in response["books"]]
    assert context.ui_books == api_data, f"❌ Mismatch!\nUI: {context.ui_books}\nAPI:{api_data}"
    print("✔ UI matches API response!")
