from selenium import webdriver
from selenium.webdriver.chrome.options import Options
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
import time

#第一个练习，打开网页，定位元素，输入，然后按搜索按钮退出
chrome_options = Options()
chrome_options.add_experimental_option("excludeSwitches", ["enable-automation"])
chrome_options.add_argument("--start-maximized")

driver = webdriver.Chrome(options=chrome_options)
driver.get("https://www.baidu.com")

from selenium.webdriver.common.by import By

wait = WebDriverWait(driver,10)

search_box = wait.until(
    EC.element_to_be_clickable((By.ID,"chat-textarea"))
)
search_box.send_keys("测试开发")

search_button = driver.find_element(By.ID,"chat-submit-button")
search_button.click()
time.sleep(60)

driver.quit()