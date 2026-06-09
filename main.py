import functions  # 💡 引入剛剛整理乾淨的工具庫
from selenium import webdriver
import undetected_chromedriver as uc # 💡 引入反偵測 Chrome 套件
from selenium.webdriver.firefox.service import Service
import time
from faker import Faker

# 初始化 Faker
fake = Faker("zh_TW")

# =====================================================================
# 🛡️ 隱身防禦設定 (UC 會自動處理絕大部分的特徵，不需手動加太多 preference)
# =====================================================================
options = uc.ChromeOptions()
# options.add_argument('--headless') # 如果以後想背景執行再開，目前先註解掉

# 初始化反偵測瀏覽器 (它會自動幫你下載與你電腦 Chrome 版本相符的驅動)
driver = uc.Chrome(options=options)

# 開啟指定的網頁
driver.get("https://accounts.google.com/signup")
time.sleep(2)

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

    # 4. 選擇系統推薦帳號
    functions.choose_or_create_username(driver, fake)
    time.sleep(4)  # 等待帳號選擇後的頁面

    # 5. 生成並填寫密碼
    functions.fill_password_page(driver)

    input("\n🚀 機器人已跑完現有流程！請在網頁上確認結果。按 [Enter] 鍵才會關閉瀏覽器...")

except Exception as e:
    print(f"❌ 過程中發生錯誤: {e}")

# finally:
#     driver.quit()