import time

from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.wait import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

driver= webdriver.Chrome()
driver.get("https://opensource-demo.orangehrmlive.com/web/index.php")
driver.maximize_window()
wait = WebDriverWait(driver, 10)
driver.implicitly_wait(5)
driver.find_element(By.NAME, "username").send_keys("Admin")
driver.find_element(By.NAME, "password").send_keys("admin123")
driver.find_element(By.XPATH,"//button[@type='submit']").click()
time.sleep(10)
# wait.until(EC.element_to_be_clickable((By.XPATH,
#                                        "//i[@class='oxd-icon bi-list oxd-topbar-header-hamburger']"))).click()
#Adding password
wait.until(EC.element_to_be_clickable((By.XPATH,
                                       "//span[text()='PIM']"))).click()
wait.until(EC.element_to_be_clickable((By.XPATH,"//button[normalize-space()='Add']"))).click()
driver.implicitly_wait(10)
wait.until(EC.element_to_be_clickable((By.XPATH,"//span[contains(@class,'oxd-switch-input')]"))).click()
time.sleep(10)
wait.until(EC.element_to_be_clickable((By.XPATH,"/html[1]/body[1]/div[1]/div[1]/div[2]/div[2]/div[1]/div[1]/form[1]/div[1]/div[2]/div[4]/div[1]/div[1]/div[1]/div[2]/input[1]"))).send_keys("a12345678")

wait.until(EC.element_to_be_clickable((By.XPATH,
                                      "/html[1]/body[1]/div[1]/div[1]/div[2]/div[2]/div[1]/div[1]/form[1]/div[1]/div[2]/div[4]/div[1]/div[2]/div[1]/div[2]/input[1]"))).send_keys("a1234567891")
time.sleep(10)
#validating password
text=wait.until(EC.element_to_be_clickable((By.XPATH,"//span[text()='Passwords do not match']"))).text

assert "Passwords do not match" == text
if text=="Passwords do not match":
    print("PASSWORD DOES NOT MATCH")
else:
    print("PASSWORD MATCH")

time.sleep(5)
