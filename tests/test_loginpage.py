from pages.LoginPage import LoginPage
import pytest
import config
from Utilities.logger import LogGen
from Utilities.ExcelUtilities import ExcelUtilites
from pages.ResetPasswordPage import ResetPasswordPage

logger = LogGen.loggen()


class TestLoginPage():
    logger.info("==========TEST CASE 01  Started==============")

    def test_TC01_validate_login_functionality(self, driver):
        logger.info("*Launch The Browser And URL")
        loginpage = LoginPage(driver)
        row = ExcelUtilites.get_row(config.TESTDATA, "data")

        for r in range(2, row + 1):
            logger.info(f"*Reading data row {r} from Excel")
            username = ExcelUtilites.read_data(config.TESTDATA, "data", r, 1)
            pasword = ExcelUtilites.read_data(config.TESTDATA, "data", r, 2)

            # Ensure browser is back at login page for every iteration
            driver.get(config.BASEURL)

            logger.info("*Entering the Username and Password")
            loginpage.login_application(username, pasword)

            logger.info("*Checking The Validation")
            if "dashboard" in loginpage.get_url():
                logger.info("*Validation Success And Excel Updated as Passed")
                ExcelUtilites.write_data(config.TESTDATA, "data", r, 3, "passed")
                loginpage.logout()  # Logout after successful login
            else:
                logger.info("*Validation Failed And Excel Updated as Failed")
                ExcelUtilites.write_data(config.TESTDATA, "data", r, 3, "failed")

    def test_TC02_verify_home_page_url(self, driver):

        logger.info("==========TEST CASE 02  STARTED==================")
        loginpage = LoginPage(driver)
        logger.info("*Opening the URL ")
        logger.info("*Validate the Home Page URL ")
        assert config.BASEURL in loginpage.get_url()
        logger.info("******** TEST CASE 02 PASSED ****************")
        logger.info("==========TEST ENDED==================")

    def test_TC03_verify_presence_of_login_fields(self, driver):

        logger.info("==========TEST CASE 03  STARTED==================")

        loginpage = LoginPage(driver)
        logger.info("Validate the presence of Username and Password fields")
        assert loginpage.is_username_field_present()
        assert loginpage.is_password_field_present()
        logger.info("Validate the enabled status of Login Fields")
        assert loginpage.is_username_field_enabled()
        assert loginpage.is_password_field_enabled()
        logger.info("==========TEST CASE 03 PASSED==================")
        logger.info("==========TEST ENDED==================")

    def test_TC07_verify_forget_password_link(self, driver):
        logger.info("==========TEST CASE 07 STARTED==================")
        loginpage = LoginPage(driver)
        resetpassword = ResetPasswordPage(driver)

        loginpage.forget_link()
        # Using specific user 'rajraj'
        resetpassword.forget_username("rajraj")
        resetpassword.click_reset_button()

        assert "Reset Password link sent successfully" in resetpassword.reset_message()
        logger.info("==========TEST CASE 07 PASSED==================")
        logger.info("==========TEST ENDED==================")






