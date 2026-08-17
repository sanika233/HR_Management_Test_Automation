from pages.BasePage import BasePage
from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions as EC
from Utilities.logger import LogGen

logger = LogGen.loggen()


class EmployeClaimPage(BasePage):
    EMPOLYEE_CLAIM_BUTTON = (By.XPATH, "//a[normalize-space()='Employee Claims']")
    STATUS_DD = (By.XPATH,
                 "//label[text()='Status']/ancestor::div[@class='oxd-input-group oxd-input-field-bottom-space']/descendant::i")
    STATUS_DD_VALUE = (By.XPATH, "//span[text()='Initiated']")
    EVENT_NAME_DD = (By.XPATH,
                     "//label[text()='Event Name']/ancestor::div[@class='oxd-input-group__label-wrapper']/following-sibling::div/descendant::i")
    CLAIM_LIST_REF_ID = (By.XPATH, "//div[@class='oxd-table-body']/descendant::div[4]")
    EVENT_NAME = (By.XPATH, "//div[@role='listbox']//div//span[text()='Medical Reimbursement']")
    SEARCH_BUTTON = (By.XPATH, "//button[normalize-space()='Search']")
    REFERANCE_ID_LOC = (By.XPATH, "//label[normalize-space()='Reference Id']/parent::div/following-sibling::div//input")
    EMPLOYEE_NAME_TEXTBOX = (By.XPATH, "//input[@placeholder='Type for hints...']")
    EMPLOYEE_NAME_SELECT = (By.XPATH, "//div[@role='listbox']/div[1]/span")
    EMP_NAME = "sanika p bhalekar"

    def __init__(self, driver):
        super().__init__(driver)

    def click_employee_claims(self):
        logger.info("*clicking employee Claim")
        self.find_element(self.EMPOLYEE_CLAIM_BUTTON).click()

    def enter_employee_name(self):
        logger.info("*Entering Empolyee Name")
        self.find_clickable_element(self.EMPLOYEE_NAME_TEXTBOX).send_keys(self.EMP_NAME)
        self.find_visible_element(self.EMPLOYEE_NAME_SELECT).click()

    def enter_refrence_id(self, ref_id):
        logger.info("*Entering Refrence ID")
        self.find_element(self.REFERANCE_ID_LOC).send_keys(ref_id)

    def enter_event_name(self):
        logger.info("*Enter Eventtype name")
        self.find_element(self.EVENT_NAME_DD).click()
        self.find_element(self.EVENT_NAME).click()

    def enter_status(self):
        logger.info("*Entering the status")
        self.find_element(self.STATUS_DD).click()
        self.find_element(self.STATUS_DD_VALUE).click()

    def enter_click_search(self):
        logger.info("*clicking search button")
        self.find_element(self.SEARCH_BUTTON).click()

    def verify_userclaim_list(self):
        logger.info("*verifying userclaim in List")
        self.wait_for(
            EC.visibility_of_element_located(self.CLAIM_LIST_REF_ID)
        )

        logger.info("*User is displayed in Claim list")

    def is_ref_display(self, ref_id):
        actual_ref = self.wait_for(
            EC.visibility_of_element_located(self.CLAIM_LIST_REF_ID)
        ).text.strip()

        logger.info(f"Expected Ref ID: {ref_id}")
        logger.info(f"Actual Ref ID: {actual_ref}")

        return actual_ref == ref_id

    def check_claim_list(self, ref_id):
        self.click_employee_claims()
        self.enter_employee_name()
        self.enter_refrence_id(ref_id)
        self.enter_event_name()
        self.enter_status()
        self.enter_click_search()
        self.verify_userclaim_list()

        return self.is_ref_display(ref_id)
