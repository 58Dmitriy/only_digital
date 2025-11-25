from selenium.webdriver.common.by import By
from pages.bace_page import BasePage
import allure
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC


class Footer(BasePage):
    """Футер"""

    FOOTER = (By.XPATH, "//footer")  # Футер стараницы
    START_A_PROJECT_BUTTON = (By.XPATH,
                              "//div[contains(@class,'Footer_grid')]/child::button")  # кнопка "Начать проект" в Футере
    MAIL = (By.XPATH, "//a[@href='mailto:hello@only.digital']") # почта для связи в футоре
    TELEPHONE = (By.XPATH, "//a[@href='tel:+7 (495) 740 99 79']") # телефон для связи в футоре
    BE = (By.XPATH, "//a[@href='https://www.behance.net/onlydigitalagency']") # ссылка на behance
    DP = (By.XPATH, "//a[@href='https://dprofile.ru/only']") # ссылка на dprofile
    TG = (By.XPATH, "//a[@href='https://t.me/onlycreativedigitalagency']") # ссылка на telegram
    VK = (By.XPATH, "//a[@href='https://vk.com/onlydigitalagency']") # ссылка на vk


    @allure.step("Проверяем отображение футера")
    def footer_is_displayed(self):
        try:
            WebDriverWait(self.driver, 10).until(
                EC.visibility_of_element_located(self.FOOTER)
            )
            return True
        except:
            return False

    @allure.step("Ищем почту для связи в футере")
    def mail_in_footer(self):
        try:
            footer = WebDriverWait(self.driver, 10).until(
                EC.presence_of_element_located(self.FOOTER)
            )
            footer.find_element(*self.MAIL)
            return True
        except:
            return False

    @allure.step("Ищем телефон для связи в футере")
    def telephone_in_footer(self):
        try:
            footer = WebDriverWait(self.driver, 10).until(
                EC.presence_of_element_located(self.FOOTER)
            )
            footer.find_element(*self.TELEPHONE)
            return True
        except:
            return False

    @allure.step("Ищем ссылку перехода в behance")
    def behance_in_footer(self):
        try:
            footer = WebDriverWait(self.driver, 10).until(
                EC.presence_of_element_located(self.FOOTER)
            )
            footer.find_element(*self.BE)
            return True
        except:
            return False

    @allure.step("Ищем ссылку перехода в dprofile")
    def dprofile_in_footer(self):
        try:
            footer = WebDriverWait(self.driver, 10).until(
                EC.presence_of_element_located(self.FOOTER)
            )
            footer.find_element(*self.DP)
            return True
        except:
            return False

    @allure.step("Ищем ссылку перехода в telegram")
    def telegram_in_footer(self):
        try:
            footer = WebDriverWait(self.driver, 10).until(
                EC.presence_of_element_located(self.FOOTER)
            )
            footer.find_element(*self.TG)
            return True
        except:
            return False

    @allure.step("Ищем ссылку перехода в vk")
    def vk_in_footer(self):
        try:
            footer = WebDriverWait(self.driver, 10).until(
                EC.presence_of_element_located(self.FOOTER)
            )
            footer.find_element(*self.VK)
            return True
        except:
            return False