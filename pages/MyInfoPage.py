from pages.BasePage import BasePage
from selenium.webdriver.common.by import By
from Utilities.logger import LogGen

logger = LogGen.loggen()


class MyInfoPage(BasePage):
    MYINFOBUTTON = (By.XPATH, "//span[text()='My Info']")
    MYINFOLIST = (By.XPATH, "//div[@role='tablist']//a")

    def __init__(self, driver):
        super().__init__(driver)

    def click_myinfo(self):
        logger.info("*clicking myinfo button")
        self.find_element(self.MYINFOBUTTON).click()

    def myinfotabs(self):
        logger.info("*clicking myinfo tab")
        elements = self.find_elements(self.MYINFOLIST)
        url = self.get_url().lower()

        for element in elements:
            option = element.is_displayed()
            if not option:
                return False
            if element.text.lower().replace(" ", "") in url:
                return True

        return False





