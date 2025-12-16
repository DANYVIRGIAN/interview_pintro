import time
from utils.driver_setup import get_driver
from pages.registration_page import RegisterPage

def test_registration_success():
    driver = get_driver()
    register_page = RegisterPage(driver)
    
    register_page.open()
    
    register_page.close_modal()
    
    register_page.fill_registration_form_student(
        full_name= f"John Doe {int(time.time())}",
        birth_place="Jakarta",
        birth_day="15",
        birth_year="2005",
        school_origin="SMA Negeri 1 Jakarta",
    )

    register_page.fill_registration_form_parent(
        parent_name="Jane Doe", 
        phone="081234567890",
        email="a.@b.com",
        address="Jl. Merdeka No. 1, Jakarta",
        postcode="12345"
    )

    register_page.get_success_message()

    register_page.get_username()
    register_page.get_password()

    register_page.click_login()
    register_page.verify_login_successful()
    register_page.user_logout()

    driver.quit()
