from selenium.webdriver.common.by import By
from pages.bace_page import BasePage
import allure
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC


class OnlyDigitalPage(BasePage):
    """Главная страница"""


    @allure.step("Открыть главную страницу")
    def open_page(self):
        self.open("https://only.digital/")

