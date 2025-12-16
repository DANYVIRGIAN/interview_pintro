from utils.driver_setup import get_driver
from pages.login_page import LoginPage

def test_login_success():
    driver = get_driver()

    login_page = LoginPage(driver)
    login_page.open()
    login_page.login("2512086", "20032003")

    assert login_page.is_dashboard_displayed()
    login_page.click_pembayaran()
    login_page.select_method_pembayaran()

    total = login_page.get_tagihan()
    assert total == "255000"

    login_page.click_bayar_tagihan()
    va_number = login_page.get_va_number()
    assert va_number != ""        
    assert va_number.isdigit()     

    kode_riwayat = login_page.get_kode_pembayaran_riwayat()
    assert kode_riwayat == va_number 

    login_page.user_logout()
    driver.quit()
