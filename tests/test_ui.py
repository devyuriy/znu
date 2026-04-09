from selenium import webdriver
from selenium.webdriver.chrome.options import Options

def test_google():
    options = Options()
    options.add_argument("--headless")

    driver = webdriver.Chrome(options=options)
    driver.get("https://google.com")

    assert "Google" in driver.title
    driver.quit()
