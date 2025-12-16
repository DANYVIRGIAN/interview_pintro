from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
# from selenium.common.exceptions import ElementClickInterceptedException

class LoginPage:
    def __init__(self, driver):
        self.driver = driver
        self.wait = WebDriverWait(driver, 10)


    # ========= HELPER =========
    def wait_and_click(self, locator):
        self.wait.until(lambda driver: driver.find_element(*locator).is_enabled())
        element = self.wait.until(EC.visibility_of_element_located(locator))
        element.click()

    # LOCATOR
    username_input = (By.NAME, "username")
    password_input = (By.NAME, "password")
    login_button = (By.XPATH, "//button[@type='submit']")
    dashboard_text = (By.XPATH, "//span[contains(text(),'Home')]")
    pembayaran_button = (By.XPATH, "//button[contains(text(),'Proses Pembayaran')]")
    detail_tagihan_text = (By.XPATH, "//div[contains(text(),'Detail Tagihan')]")
    method_pembayaran_button = (By.XPATH, "//div[@class='unselected-channel']")
    mandiri_VA_option = (By.XPATH, "//input[@data-text = 'Virtual Account Mandiri']")
    apply_pembayaran_button = (By.XPATH, "//button[contains(text(),'Pilih Pembayaran')]")
    bayar_tagihan_button = (By.XPATH, "//button[contains(text(),'Bayar Tagihan')]")
    total_tagihan_text = (By.XPATH, "//div[@class='total_tagihan']")
    payment_success_text = (By.XPATH, "//div[contains(text(),'Batas Akhir Pembayaran')]")
    kembali_button = (By.XPATH,"//button[contains(text(),'Kembali')]")
    nomor_VA_text = (By.XPATH, "//div[@id='copyVa']")
    riwayat_transaksi_page = (By.XPATH, "//div[contains(text(),'Riwayat Transaksi')]")
    latest_payment_record = (By.XPATH, "//div[@id='content']//table/tbody/tr[1]/td//a")
    kodepembayaran_text = (By.XPATH, "//div[normalize-space()='Kode Pembayaran']/following-sibling::div/div")
    logout_button = (By.XPATH, "//div[@class='sidebar-footer']//div//img")
    close_modal_button = (By.XPATH, "//button[@class='btn-close']")

    # ACTION
    def open(self):
        self.driver.get("https://pmb-dev-alazharpontianak.pintro.id/login")

    def login(self, username, password):
        self.wait.until(EC.visibility_of_element_located(self.username_input)).send_keys(username)
        self.driver.find_element(*self.password_input).send_keys(password)
        self.wait.until(EC.element_to_be_clickable(self.login_button)).click()

    def is_dashboard_displayed(self):
        return self.wait.until(
            EC.visibility_of_element_located(self.dashboard_text)
        ).is_displayed()
    
    def click_pembayaran(self):
        self.wait.until(EC.element_to_be_clickable(self.pembayaran_button)).click()
        self.wait.until(EC.visibility_of_element_located(self.detail_tagihan_text))

    def select_method_pembayaran(self):
        self.wait.until(EC.element_to_be_clickable(self.method_pembayaran_button)).click()
        self.wait.until(EC.element_to_be_clickable(self.mandiri_VA_option)).click()
        self.wait.until(EC.element_to_be_clickable(self.apply_pembayaran_button)).click()

    def get_tagihan(self):
        text = self.wait.until(
        EC.visibility_of_element_located(self.total_tagihan_text)
        ).text
        return text.replace("Rp.", "").replace(",", "").strip()
    
    def click_bayar_tagihan(self):
        self.wait.until(EC.element_to_be_clickable(self.bayar_tagihan_button)).click()

    def get_va_number(self):
        self.wait.until(
            EC.visibility_of_element_located(self.payment_success_text)
        )
        va_number = self.wait.until(
            EC.visibility_of_element_located(self.nomor_VA_text)
        ).text
        return va_number
    
    def get_kode_pembayaran_riwayat(self):
        self.wait.until(EC.element_to_be_clickable(self.kembali_button)).click()
        self.wait.until(EC.visibility_of_element_located(self.riwayat_transaksi_page))
        self.wait.until(EC.element_to_be_clickable(self.riwayat_transaksi_page)).click()
        self.wait_and_click(self.latest_payment_record)
        kode_pembayaran = self.wait.until(
            EC.visibility_of_element_located(self.kodepembayaran_text)
        ).text
        self.wait.until(EC.element_to_be_clickable(self.close_modal_button)).click()
        return kode_pembayaran
    
    def user_logout(self):
        self.wait.until(EC.element_to_be_clickable(self.logout_button)).click()


        