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


def choose_or_create_username(driver, fake):
    """處理第三頁（相容雙版本）：
    不論是 Google 推薦帳號（單選鈕）還是要求自訂帳號（輸入框），都能自動搞定！
    """
    print("正在檢查第三頁的表單類型...")
    time.sleep(1) # 稍微等待確保頁面元素渲染完成

    # 1. 嘗試抓取「推薦帳號單選鈕」
    username_options = driver.find_elements(By.NAME, "usernameRadio")
    
    # 2. 嘗試抓取「自訂帳號輸入框」
    username_input_list = driver.find_elements(By.NAME, "Username")

    # === 分流處理 ===
    if username_options:
        # 【狀況 A：有推薦帳號】
        print("偵測到【推薦帳號單選鈕】，正在選取第一個推薦選項...")
        driver.execute_script("arguments[0].click();", username_options[0])
        print("成功選定第一個推薦的帳號！")
        
    elif username_input_list:
        # 【狀況 B：沒有推薦，必須自己輸入】
        print("偵測到【自訂帳號輸入框】，正在生成隨機帳號...")
        username_input = username_input_list[0]
        
        # 利用 Faker 的英文字、數字組合出一個隨機帳號（例如: bsmith834）
        # 加上 random 數字是為了大幅降低「帳號已被註冊」的重複機率
        random_user_str = f"{fake.user_name()}{random.randint(100, 9999)}"
        
        username_input.clear()
        username_input.send_keys(random_user_str)
        print(f"✍️ 成功填入自訂帳號: {random_user_str}")
        
    else:
        # 【狀況 C：防呆機制】
        print("❌ 警告：此頁面既沒有推薦單選鈕，也沒有自訂輸入框！")

    # 3. 稍微等待數據寫入
    time.sleep(1)

    # 4. 點擊「下一步」按鈕
    next_btn = driver.find_element(By.XPATH, '//*[text()="下一步"]')
    next_btn.click()
    print("【第三頁】帳號表單已提交。")



def fill_password_page(driver):
    #"""處理第四頁：隨機生成符合規範的強固密碼，填入並點擊下一步"""
    print("正在生成隨機密碼...")
    
    # 1. 隨機生成強固密碼（1個大寫 + 1個小寫 + 2個數字 + 6個隨機英數，確保符合 Google 規範）
    upper = random.choice("ABCDEFGHIJKLMNOPQRSTUVWXYZ")
    lower = random.choice("abcdefghijklmnopqrstuvwxyz")
    digits = "".join(random.choices("0123456789", k=2))
    remain = "".join(random.choices("abcdefghijklmnopqrstuvwxyzABCDEFGHIJKLMNOPQRSTUVWXYZ0123456789", k=6))
    
    # 打散組合變成最終密碼
    password_list = list(upper + lower + digits + remain)
    random.shuffle(password_list)
    generated_password = "".join(password_list)
    
    print(f"🔑 本次生成的隨機密碼為: {generated_password} (請拿小本本記起來)")

    # 2. 定位「密碼」與「確認密碼」輸入框
    passwd_input = driver.find_element(By.NAME, "Passwd")
    passwd_again_input = driver.find_element(By.NAME, "PasswdAgain")

    # 3. 清除並填入密碼
    passwd_input.clear()
    passwd_input.send_keys(generated_password)
    time.sleep(0.5)  # 稍微停頓模擬真人輸入
    
    passwd_again_input.clear()
    passwd_again_input.send_keys(generated_password)
    print("密碼與確認密碼填寫完成。")

    # 4. 點擊「下一步」按鈕
    time.sleep(1)
    next_btn = driver.find_element(By.XPATH, '//*[text()="下一步"]')
    next_btn.click()
    print("【第四頁】密碼表單已提交。")