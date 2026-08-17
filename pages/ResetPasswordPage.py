from selenium.webdriver.common.by import By
from pages.BasePage import BasePage
from Utilities.logger import LogGen

logger = LogGen.loggen()

class ResetPasswordPage(BasePage):
    USERNAME_INPUT = (By.NAME, "username")
    RESET_BUTTON = (By.XPATH, "//button[@type='submit']")
    CONFIRM_MESSAGE = (By.XPATH, "//h6[contains(@class,'orangehrm-forgot-password-title')]")

    def forget_username(self, username):
        logger.info(f"*Entering username for password reset: {username}")
        self.enter_text(self.USERNAME_INPUT, username)

    def click_reset_button(self):
        logger.info("*Clicking reset button")
        self.click(self.RESET_BUTTON)

    def reset_message(self):
        logger.info("*Getting Confirmation Message")
        return self.find_visible_element(self.CONFIRM_MESSAGE).text