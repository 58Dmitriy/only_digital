import pytest
from pages.only_digital import OnlyDigitalPage
from pages.footer import Footer
import allure
from utils.test_data import *


@pytest.mark.ui
@pytest.mark.parametrize("page_name,page_path", TEST_PAGES)
def test_footer_is_displayed(driver, page_name, page_path):
    only_digital_page = OnlyDigitalPage(driver)
    footer = Footer(driver)

    with allure.step(f"Проверяем футер на странице '{page_name}'"):
        only_digital_page.open_specific_page(page_path)
        assert footer.footer_is_displayed()
        assert footer.behance_in_footer()
        assert footer.dprofile_in_footer()
        assert footer.telegram_in_footer()
        assert footer.vk_in_footer()
        assert footer.mail_in_footer()
        assert footer.telephone_in_footer()
