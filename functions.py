import random
import time
from selenium.webdriver.common.by import By
from selenium.webdriver.common.action_chains import ActionChains

# =====================================================================
# 🛠️ 自動化功能函式庫 (Functions) - 這裡只負責定義，不負責執行
# =====================================================================

def fill_name_page(driver, fake):
    """處理第一頁：生成並填寫隨機姓名，然後點擊下一步"""
    random_first_name = fake.first_name()
    random_last_name = fake.last_name()

    first_name_input = driver.find_element(By.NAME, "firstName")
    last_name_input = driver.find_element(By.NAME, "lastName")

    first_name_input.send_keys(random_first_name)
    last_name_input.send_keys(random_last_name)

    first_next_btn = driver.find_element(By.XPATH, '//button[div[@class="VfPpkd-RLmnJb"]]')
    first_next_btn.click()
    print("【第一頁】姓名已提交。")


def fill_basic_info(driver):
    """處理第二頁：隨機填寫年、月、日"""
    # 年份
    random_year = str(random.randint(1980, 2005))
    year_input = driver.find_element(By.XPATH, '//input[@id="year"]')
    year_input.clear()
    year_input.send_keys(random_year)

    # 月份
    month_dropdown = driver.find_element(By.XPATH, '//*[@id="month"]//div[@class="VfPpkd-aPP78e"]')
    month_dropdown.click()
    time.sleep(0.5)
    random_month_num = str(random.randint(1, 12))
    month_option = driver.find_element(By.XPATH, f'//li[@data-value="{random_month_num}"]')
    month_option.click()

    # 日期
    random_day = str(random.randint(1, 28))
    day_input = driver.find_element(By.ID, "day")
    day_input.clear()
    day_input.send_keys(random_day)
    print(f"【第二頁】生日填寫完成：{random_year}/{random_month_num}/{random_day}")


def fill_gender(driver):
    """處理第二頁：運用座標位移隨機選擇性別，並點擊下一步提交"""
    time.sleep(1)  # 確保月份選單已完全收合
    
    # 點開性別選單
    gender_dropdown = driver.find_elements(By.CLASS_NAME, "VfPpkd-aPP78e")[1]
    driver.execute_script("arguments[0].click();", gender_dropdown)
    time.sleep(1)  # 等待下拉動畫

    # 隨機選擇
    random_gender_choice = random.randint(1, 2)
    actions = ActionChains(driver)

    if random_gender_choice == 1:
        actions.move_to_element_with_offset(gender_dropdown, 0, 40).click().perform()
    else:
        actions.move_to_element_with_offset(gender_dropdown, 0, 80).click().perform()
    print(f"【第二頁】性別選擇完成。")

    # 點擊下一頁
    time.sleep(1)
    second_next_btn = driver.find_element(By.XPATH, '//*[text()="下一步"]')
    second_next_btn.click()
    print("【第二頁】表單已提交。")