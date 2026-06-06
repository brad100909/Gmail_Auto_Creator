"""
反偵測瀏覽器自動化核心
使用 undetected-chromedriver 繞過常見反爬機制
"""

import undetected_chromedriver as uc
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.common.action_chains import ActionChains
import time
import random
import json
import os


PROFILE_DIR = os.path.join(os.path.dirname(__file__), "chrome_profile")
COOKIES_FILE = os.path.join(os.path.dirname(__file__), "cookies.json")


def human_delay(min_sec=0.8, max_sec=2.5):
    """模擬人類操作間隔"""
    time.sleep(random.uniform(min_sec, max_sec))


def human_type(element, text, min_delay=0.05, max_delay=0.2):
    """模擬人類逐字輸入"""
    for char in text:
        element.send_keys(char)
        time.sleep(random.uniform(min_delay, max_delay))


def create_driver(headless=False, use_profile=True):
    """
    建立反偵測 Chrome Driver

    Args:
        headless: 是否無頭模式（建議 False，headless 更容易被偵測）
        use_profile: 是否使用持久化 Profile（保留 Cookie/Session）
    """
    options = uc.ChromeOptions()

    # 使用持久化 Profile，保留登入狀態
    if use_profile:
        os.makedirs(PROFILE_DIR, exist_ok=True)
        options.add_argument(f"--user-data-dir={PROFILE_DIR}")

    # 基本設定
    options.add_argument("--no-sandbox")
    options.add_argument("--disable-dev-shm-usage")
    options.add_argument("--disable-blink-features=AutomationControlled")

    # 真實視窗大小（避免使用預設值）
    options.add_argument("--window-size=1366,768")

    # 語言設定（避免異常）
    options.add_argument("--lang=zh-TW")

    driver = uc.Chrome(options=options, headless=headless)

    # 隱藏 webdriver 特徵
    driver.execute_script(
        "Object.defineProperty(navigator, 'webdriver', {get: () => undefined})"
    )

    # 設定真實的螢幕解析度參數
    driver.execute_cdp_cmd("Emulation.setDeviceMetricsOverride", {
        "width": 1366,
        "height": 768,
        "deviceScaleFactor": 1,
        "mobile": False,
    })

    return driver


def save_cookies(driver, filepath=COOKIES_FILE):
    """儲存 Cookie 到檔案"""
    cookies = driver.get_cookies()
    with open(filepath, "w", encoding="utf-8") as f:
        json.dump(cookies, f, ensure_ascii=False, indent=2)
    print(f"[+] Cookie 已儲存：{len(cookies)} 筆")


def load_cookies(driver, url, filepath=COOKIES_FILE):
    """載入 Cookie（需先開啟目標域名）"""
    if not os.path.exists(filepath):
        print("[-] 找不到 Cookie 檔案，請先手動登入")
        return False

    driver.get(url)
    human_delay(1, 2)

    with open(filepath, "r", encoding="utf-8") as f:
        cookies = json.load(f)

    for cookie in cookies:
        # 移除無法直接設定的欄位
        cookie.pop("sameSite", None)
        try:
            driver.add_cookie(cookie)
        except Exception:
            pass

    driver.refresh()
    human_delay(2, 3)
    print(f"[+] Cookie 已載入：{len(cookies)} 筆")
    return True


def wait_and_click(driver, selector, by=By.CSS_SELECTOR, timeout=10):
    """等待元素出現後點擊"""
    element = WebDriverWait(driver, timeout).until(
        EC.element_to_be_clickable((by, selector))
    )
    # 模擬滑鼠移動到元素再點擊
    ActionChains(driver).move_to_element(element).pause(
        random.uniform(0.2, 0.5)
    ).click().perform()
    return element


def wait_for_element(driver, selector, by=By.CSS_SELECTOR, timeout=10):
    """等待元素出現"""
    return WebDriverWait(driver, timeout).until(
        EC.presence_of_element_located((by, selector))
    )


def scroll_to_element(driver, element):
    """滾動到元素位置"""
    driver.execute_script(
        "arguments[0].scrollIntoView({behavior: 'smooth', block: 'center'});",
        element
    )
    human_delay(0.5, 1.0)


def random_scroll(driver, times=3):
    """隨機滾動頁面（模擬閱讀行為）"""
    for _ in range(times):
        scroll_amount = random.randint(200, 600)
        driver.execute_script(f"window.scrollBy(0, {scroll_amount});")
        human_delay(0.5, 1.5)
