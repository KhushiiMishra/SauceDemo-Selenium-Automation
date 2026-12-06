# Test Case
#1. Open Web Browser (Chrome/Edge/Firefox)
#2. Open URL https://www.saucedemo.com/
#3. Enter username (standard_user)
#4. Enter password (secret_sauce)
#5. Click on Login
#6. Capture title of the home page (Actual title)
#7. Verify title of the page : Swag Labs (Expected)
#8. Close browser


from selenium import webdriver
from selenium.webdriver.common.by import By

driver = webdriver.Chrome()

driver.get("https://www.saucedemo.com/")

driver.find_element(By.NAME,"user-name").send_keys("standard_user")

driver.find_element(By.ID, "password").send_keys("secret_sauce")

driver.find_element(By.ID, "login-button").click()

act_title=driver.title
exp_title= "Swag Labs"

if act_title == exp_title:
    print("Login Test passed")
else:
    print("Login Test failed")

    driver.close()