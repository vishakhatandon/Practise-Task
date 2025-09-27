import time

from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.wait import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
#driver creation
driver= webdriver.Chrome()
driver.get("https://opensource-demo.orangehrmlive.com/web/index.php")
driver.maximize_window()
wait = WebDriverWait(driver, 10)
driver.implicitly_wait(5)
# Admin login
driver.find_element(By.NAME, "username").send_keys("Admin")
driver.find_element(By.NAME, "password").send_keys("admin123")
driver.find_element(By.XPATH,"//button[@type='submit']").click()
time.sleep(5)
# wait.until(EC.element_to_be_clickable((By.XPATH,
#                                        "//i[@class='oxd-icon bi-list oxd-topbar-header-hamburger']"))).click()
#Newuser creation
newuserfirst="abcxywew"
newuserlast="defghih"
pwd="a12345678"
wait.until(EC.element_to_be_clickable((By.XPATH,
                                       "//span[text()='PIM']"))).click()
wait.until(EC.element_to_be_clickable((By.XPATH,"//button[normalize-space()='Add']"))).click()
wait.until(EC.element_to_be_clickable((By.NAME, "firstName"))).send_keys(newuserfirst)
wait.until(EC.element_to_be_clickable((By.NAME, "lastName"))).send_keys(newuserlast)
#Add employee
driver.implicitly_wait(10)
wait.until(EC.element_to_be_clickable((By.XPATH,"//span[contains(@class,'oxd-switch-input')]"))).click()
time.sleep(10)
wait.until(EC.element_to_be_clickable((By.XPATH,"/html[1]/body[1]/div[1]/div[1]/div[2]/div[2]/div[1]/div[1]/form[1]/div[1]/div[2]/div[3]/div[1]/div[1]/div[1]/div[2]/input[1]"))).send_keys(newuserfirst)

wait.until(EC.element_to_be_clickable((By.XPATH,"/html[1]/body[1]/div[1]/div[1]/div[2]/div[2]/div[1]/div[1]/form[1]/div[1]/div[2]/div[4]/div[1]/div[1]/div[1]/div[2]/input[1]"))).send_keys(pwd)

wait.until(EC.element_to_be_clickable((By.XPATH,
                                      "/html[1]/body[1]/div[1]/div[1]/div[2]/div[2]/div[1]/div[1]/form[1]/div[1]/div[2]/div[4]/div[1]/div[2]/div[1]/div[2]/input[1]"))).send_keys(pwd)

time.sleep(5)
wait.until(EC.element_to_be_clickable((By.XPATH,"//button[@type='submit']"))).click()
time.sleep(10)
#logout admin user
wait.until(EC.element_to_be_clickable((By.XPATH,"//p[@class='oxd-userdropdown-name']"))).click()
wait.until(EC.element_to_be_clickable((By.XPATH,"//ul[contains(@class,'oxd-dropdown-menu')]/li[4]"))).click()
time.sleep(5)

#login as new user
driver.implicitly_wait(5)
driver.find_element(By.NAME, "username").send_keys(newuserfirst)
driver.find_element(By.NAME, "password").send_keys(pwd)
driver.find_element(By.XPATH,"//button[@type='submit']").click()
time.sleep(5)
driver.find_element(By.XPATH, "//h6[text()='Dashboard']")
print("Dashboard is displayed. Employee creation and login successful.")
time.sleep(5)


