
import time
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.common.keys import Keys
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.ui import WebDriverWait

BASE_URL = "https://opensource-demo.orangehrmlive.com"
USERNAME = "Admin"
PASSWORD = "admin123"


def setup_driver():
    driver = webdriver.Chrome()
    driver.maximize_window()
    wait = WebDriverWait(driver, 15)
    return driver, wait


def login(driver, wait):
    driver.get(f"{BASE_URL}/web/index.php/auth/login")
    wait.until(EC.visibility_of_element_located((By.NAME, "username"))).send_keys(USERNAME)
    driver.find_element(By.NAME, "password").send_keys(PASSWORD)
    driver.find_element(By.XPATH, "//button[@type='submit']").click()
    wait.until(EC.visibility_of_element_located((By.XPATH, "//span[text()='PIM']")))


# ===============================
# TEST 1: View Employee List
# ===============================
def test_view_employee_list():
    driver, wait = setup_driver()
    login(driver, wait)
    driver.get(f"{BASE_URL}/web/index.php/pim/viewEmployeeList")

    header = wait.until(EC.visibility_of_element_located((By.XPATH, "//h6[contains(@class,'oxd-text--h6')]")))
    assert header.is_displayed()

    wait.until(EC.visibility_of_element_located((By.XPATH, "//label[text()='Employee Name']")))
    wait.until(EC.visibility_of_element_located((By.XPATH, "//label[text()='Employee Id']")))
    wait.until(EC.visibility_of_element_located((By.XPATH, "//label[text()='Employment Status']")))

    emp_name = wait.until(EC.visibility_of_element_located(
        (By.XPATH, "//label[text()='Employee Name']/../following-sibling::div//input")))
    emp_name.send_keys("juan")
    time.sleep(1)
    emp_name.send_keys(Keys.ARROW_DOWN, Keys.ENTER)

    driver.find_element(By.XPATH, "//button[normalize-space()='Search']").click()
    wait.until(EC.visibility_of_element_located((By.XPATH, "//div[contains(@class,'oxd-table')]")))
    driver.quit()


# ===============================
# TEST 1B: Negative Search Employee
# ===============================
def test_view_employee_list_invalid():
    driver, wait = setup_driver()
    login(driver, wait)
    driver.get(f"{BASE_URL}/web/index.php/pim/viewEmployeeList")

    emp_name = wait.until(EC.visibility_of_element_located(
        (By.XPATH, "//label[text()='Employee Name']/../following-sibling::div//input")))
    emp_name.send_keys("invalidname123")
    time.sleep(1)

    driver.find_element(By.XPATH, "//button[normalize-space()='Search']").click()

    no_records = wait.until(EC.visibility_of_element_located((By.XPATH, "//span[text()='No Records Found']")))
    assert no_records.is_displayed()
    driver.quit()


# ===============================
# HELPER: Add a New Employee and Return Employee ID
# ===============================
def add_temp_employee(driver, wait, first_name="TempFirst", middle_name="TempMiddle", last_name="TempLast"):
    driver.get(f"{BASE_URL}/web/index.php/pim/addEmployee")
    wait.until(EC.visibility_of_element_located((By.NAME, "firstName"))).send_keys(first_name)
    driver.find_element(By.NAME, "middleName").send_keys(middle_name)
    driver.find_element(By.NAME, "lastName").send_keys(last_name)

    emp_id = driver.find_element(By.XPATH,
                                 "//label[text()='Employee Id']/../following-sibling::div/input").get_attribute("value")
    submit_button = wait.until(EC.element_to_be_clickable((By.XPATH, "//button[@type='submit']")))
    driver.execute_script("arguments[0].click();", submit_button)
    time.sleep(1)  # wait for save
    return emp_id


# ===============================
# TEST 2: Add Employee
# ===============================
def test_add_employee():
    driver, wait = setup_driver()
    login(driver, wait)
    emp_id = add_temp_employee(driver, wait, "Joei", ",", "Velasco")
    print("Generated Employee ID:", emp_id)
    driver.quit()


# ===============================
# TEST 3: View PIM Reports
# ===============================
def test_view_pim_reports():
    driver, wait = setup_driver()
    login(driver, wait)
    driver.get(f"{BASE_URL}/web/index.php/pim/viewDefinedPredefinedReports")

    header = wait.until(EC.visibility_of_element_located((By.XPATH, "//h6[contains(@class,'oxd-text--h6')]")))
    assert header.is_displayed()

    add_button = wait.until(EC.visibility_of_element_located((By.XPATH, "//button[normalize-space()='Add']")))
    assert add_button.is_displayed()

    report_name = wait.until(EC.visibility_of_element_located((By.XPATH, "//input[@placeholder='Type for hints...']")))
    report_name.send_keys("Employee")
    time.sleep(1)
    report_name.send_keys(Keys.ARROW_DOWN, Keys.ENTER)

    driver.find_element(By.XPATH, "//button[normalize-space()='Search']").click()
    wait.until(EC.visibility_of_element_located((By.XPATH, "//div[contains(@class,'oxd-table')]")))
    driver.quit()


if __name__ == "__main__":
    test_view_employee_list()
    test_view_employee_list_invalid()
    test_add_employee()
    test_view_pim_reports()
