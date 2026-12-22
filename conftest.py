import pytest
from selenium import webdriver
from selenium.webdriver.firefox.options import Options


def pytest_addoption(parser):
    parser.addoption(
        "--language",
        action="store",
        default="en",
        help="Language for browser locale, e.g. es, fr, ru"
    )


@pytest.fixture(scope="function")
def browser(request):
    language = request.config.getoption("--language")

    options = Options()
    # Устанавливаем локаль для Firefox
    options.set_preference("intl.accept_languages", language)

    driver = webdriver.Firefox(options=options)
    yield driver
    driver.quit()