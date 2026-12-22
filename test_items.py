import time
from selenium.webdriver.common.by import By


def test_add_to_cart_button_is_present(browser):
    browser.get(
        "http://selenium1py.pythonanywhere.com/catalogue/coders-at-work_207/"
    )

    time.sleep(30)

    button = browser.find_elements(By.CSS_SELECTOR, ".btn-add-to-basket")

    assert button, (
        "Кнопка добавления в корзину не найдена на странице товара"
    )