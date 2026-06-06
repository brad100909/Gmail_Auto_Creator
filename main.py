import functions  # 💡 引入剛剛整理乾淨的工具庫
from selenium import webdriver
from selenium.webdriver.firefox.service import Service
import time
from faker import Faker

# 初始化 Faker，指定為台灣中文 (zh_TW)
fake = Faker("zh_TW")

# 1. 初始化 Firefox 瀏覽器
driver = webdriver.Firefox()

# 開啟指定的網頁
driver.get("https://accounts.google.com/signup")
time.sleep(2)  # 給網頁一點初始載入時間

# =====================================================================
# 🚀 主程式流程控制 (用 Try-Except 安全包覆)
# =====================================================================
try:
    # 1. 跑第一頁流程
    functions.fill_name_page(driver, fake)
    time.sleep(4)  # 等待第二頁載入

    # 2. 填寫生日
    functions.fill_basic_info(driver)
    
    # 3. 填寫性別並送出
    functions.fill_gender(driver)
    time.sleep(4)  # 等待第三頁載入
    
    print("🎉 恭喜！成功抵達第三頁（帳號密碼設定頁）！")

except Exception as e:
    print(f"❌ 過程中發生錯誤: {e}")

# finally:
#     driver.quit()