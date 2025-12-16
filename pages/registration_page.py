from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
import time

class RegisterPage:
    def __init__(self, driver):
        self.driver = driver
        self.wait = WebDriverWait(driver, 10)


    #HELPER
    def select_option_by_js(self, locator, value):
        element = self.wait.until(EC.presence_of_element_located(locator))
        self.driver.execute_script("arguments[0].value = arguments[1];", element, value)
        self.driver.execute_script("arguments[0].dispatchEvent(new Event('change'));", element)

    def scroll_to_element(self, element):
        self.driver.execute_script("arguments[0].scrollIntoView({block: 'center'});", element)
        return element
    
    def scroll_to_element_with_offset(self, element, offset=200):
        self.driver.execute_script(
        "window.scrollTo({top: arguments[0].getBoundingClientRect().top + window.scrollY - arguments[1], behavior: 'smooth'});",
        element,
        offset,
    )
        return element


    
    #LOCATOR
    close_button_modal = (By.XPATH, "//button[contains(text(),'Baik, Saya mengerti')]")
    nama_lengkap_field = (By.XPATH, "//input[@placeholder='Isi nama lengkap']")
    tempatlahir_field = (By.XPATH, "//input[@placeholder='Tempat Lahir']")
    tanggal_field = (By.XPATH, "//input[@name='dob_day']")
    bulan_field = (By.XPATH, "//select[@name='dob_month']")
    tahun_field = (By.XPATH, "//input[@name='dob_year']")
    sekolah_pilihan_pilih_angkatan_field = (By.XPATH, "//select[@title='Pilih Satuan Pendidikan']")
    sekolah_pilihan_pilih_angkatan_field_SMP = (By.XPATH, "//select[@title='Pilih Satuan Pendidikan']/option[contains(text(),'SMP')]")
    sekolah_pilihan_pilih_angkatan_field_departement = (By.XPATH, "//select[@id='ng_department_id']")
    sekolah_pilihan_pilih_angkatan_field_departement_option = (By.XPATH, "//select[@id='ng_department_id']/option[2]")
    tipe_pendaftaran_field = (By.XPATH, "//select[@id='ng_applicant_type_id']")
    tipe_pendaftaran_field_option = (By.XPATH, "//select[@id='ng_applicant_type_id']/option[2]")
    kelas_pilihan_field = (By.XPATH, "//select[@id='ng_class_level_id']")
    kelas_pilihan_field_option = (By.XPATH, "//select[@id='ng_class_level_id']/option[2]")
    kelas_pilihan_field_kategori = (By.XPATH, "//select[@id='ng_class_type_id']")
    kelas_pilihan_field_kategori_option = (By.XPATH, "//select[@id='ng_class_type_id']/option[2]")
    metode_seleksi_field = (By.XPATH, "//select[@name='test_type']")
    metode_seleksi_field_option = (By.XPATH, "//select[@name='test_type']/option[2]")
    asal_sekolah_field = (By.XPATH, "//button[@data-id='school_of_origin_type']")
    asal_sekolah_field_option = (By.XPATH, "//div[@class='dropdown-menu show']//span[text()='Swasta']")
    asal_sekolah_field_input = (By.XPATH, "//input[@name='school_of_origin']")
    informasi_pendaftaran_field = (By.XPATH, "//button[@title='Pilih Sumber']")
    informasi_pendaftaran_field_option = (By.XPATH, "//div[@class='dropdown-menu show']//span[text()='Internet']")
    alasan_mendaftar_field = (By.XPATH, "//button[@title='Pilih Alasan Anda Mendaftar']")
    alasan_mendaftar_field_option = (By.XPATH, "//div[@class='dropdown-menu show']//span[text()='Dekat Dari Kantor']")
    lanjutkan_button = (By.XPATH, "//button[@id='next']")
    nama_lengkap_field_ortu = (By.XPATH, "//input[@name='enquirer']")
    hubungan_pendaftar_field = (By.XPATH, "//button[@title='Pilih hubungan pendaftar dengan murid']")
    hubungan_pendaftar_field_option = (By.XPATH, "//div[@class='dropdown-menu show']//span[text()='Ayah']")
    alamat_domisili_field = (By.XPATH, "//textarea[@name='address']")
    kontak_handphone_field = (By.XPATH, "//input[@name='cellphone']")
    kontak_email_field = (By.XPATH, "//input[@name='email']")
    negara_field = (By.XPATH, "//button[@title='Pilih Negara']")
    negara_field_option_id = (By.XPATH, "//span[text()='INDONESIA']")
    negara_field_input = (By.XPATH, "//button[@data-id='ng_country_id']/following-sibling::div/div[@class='bs-searchbox']/input")
    provinsi_field = (By.XPATH, "//button[@data-id='ng_region_id']")
    provinsi_field_option = (By.XPATH, "//span[text()='JAWA TIMUR']")
    provinsi_field_input = (By.XPATH, "//button[@data-id='ng_region_id']/following-sibling::div/div[@class='bs-searchbox']/input")
    city_field = (By.XPATH, "//button[@data-id='ng_city_id']")
    city_field_option = (By.XPATH, "//span[text()='KOTA MALANG']")
    city_field_input = (By.XPATH, "//button[@data-id='ng_city_id']/following-sibling::div/div[@class='bs-searchbox']/input")  
    postcode_field = (By.XPATH, "//input[@name='postcode']")
    TnC_checkbox = (By.XPATH, "//input[@name='terms']")
    success_message = (By.XPATH, "//span[text()='Selamat! Pendaftaran anda telah berhasil.']")
    username_getter = (By.XPATH, "//div[@id='body_password']//input[@type='text']")
    password_getter = (By.XPATH, "//div[@id='body_password']//input[@id='password_type']")
    password_show_button = (By.XPATH, "//div[@id='show_password']//img")
    login_button = (By.XPATH, "//button[@type='submit']")
    selanjutnya_button = (By.XPATH, "/html/body/div/main/div/div/div[2]/div[2]/div/form/div/div[2]/div[2]/button[1]")
    dashboard_text = (By.XPATH, "//span[contains(text(),'Home')]")
    logout_button = (By.XPATH, "//div[@class='sidebar-footer']//div//img")

    # ACTION
    def open(self):
        self.driver.get("https://pmb-dev-alazharpontianak.pintro.id/enroll-new")

    def close_modal(self):
        self.wait.until(EC.element_to_be_clickable(self.close_button_modal)).click()
        time.sleep(2)

    def fill_registration_form_student(self, full_name, birth_place, birth_day, birth_year , school_origin):
        self.wait.until(EC.visibility_of_element_located(self.nama_lengkap_field)).send_keys(full_name)
        self.wait.until(EC.visibility_of_element_located(self.tempatlahir_field)).send_keys(birth_place)
        self.wait.until(EC.visibility_of_element_located(self.tanggal_field)).send_keys(birth_day)
        
        self.select_option_by_js(self.bulan_field, '3')
        
        self.wait.until(EC.visibility_of_element_located(self.tahun_field)).send_keys(birth_year)
        
        element_tahun = self.wait.until(EC.visibility_of_element_located(self.tahun_field))
        self.scroll_to_element_with_offset(element_tahun, 200)
        time.sleep(2)

        self.wait.until(EC.element_to_be_clickable(self.sekolah_pilihan_pilih_angkatan_field)).click()
        self.wait.until(EC.element_to_be_clickable(self.sekolah_pilihan_pilih_angkatan_field_SMP)).click()
        self.wait.until(EC.element_to_be_clickable(self.sekolah_pilihan_pilih_angkatan_field_departement)).click()
        self.wait.until(EC.element_to_be_clickable(self.sekolah_pilihan_pilih_angkatan_field_departement_option)).click()

        self.wait.until(EC.element_to_be_clickable(self.tipe_pendaftaran_field)).click()
        self.wait.until(EC.element_to_be_clickable(self.tipe_pendaftaran_field_option)).click() 

        self.wait.until(EC.element_to_be_clickable(self.kelas_pilihan_field)).click()
        self.wait.until(EC.element_to_be_clickable(self.kelas_pilihan_field_option)).click()

        self.wait.until(EC.element_to_be_clickable(self.kelas_pilihan_field_kategori)).click()
        self.wait.until(EC.element_to_be_clickable(self.kelas_pilihan_field_kategori_option)).click()

        element_scroll = self.wait.until(EC.visibility_of_element_located(self.metode_seleksi_field))
        self.scroll_to_element_with_offset(element_scroll, 200)
        
        time.sleep(1)
        self.wait.until(EC.element_to_be_clickable(self.metode_seleksi_field)).click()
        self.wait.until(EC.element_to_be_clickable(self.metode_seleksi_field_option)).click()
        
        time.sleep(1)
        self.wait.until(EC.element_to_be_clickable(self.asal_sekolah_field)).click()
        self.wait.until(EC.element_to_be_clickable(self.asal_sekolah_field_option)).click()
        self.wait.until(EC.visibility_of_element_located(self.asal_sekolah_field_input)).send_keys(school_origin)

        self.wait.until(EC.element_to_be_clickable(self.informasi_pendaftaran_field)).click()
        self.wait.until(EC.element_to_be_clickable(self.informasi_pendaftaran_field_option)).click()

        self.wait.until(EC.element_to_be_clickable(self.alasan_mendaftar_field)).click()
        self.wait.until(EC.element_to_be_clickable(self.alasan_mendaftar_field_option)).click()

        self.wait.until(EC.element_to_be_clickable(self.lanjutkan_button)).click()  
        time.sleep(2)

    def fill_registration_form_parent(self, parent_name, phone, email, address, postcode):
            self.wait.until(EC.visibility_of_element_located(self.nama_lengkap_field_ortu)).send_keys(parent_name)

            self.wait.until(EC.visibility_of_element_located(self.hubungan_pendaftar_field)).click()
            self.wait.until(EC.visibility_of_element_located(self.hubungan_pendaftar_field_option)).click()

            self.wait.until(EC.visibility_of_element_located(self.alamat_domisili_field)).send_keys(address)
            self.wait.until(EC.visibility_of_element_located(self.kontak_handphone_field)).send_keys(phone)
            self.wait.until(EC.visibility_of_element_located(self.kontak_email_field)).send_keys(email)

            element_TnC = self.wait.until(EC.visibility_of_element_located(self.TnC_checkbox))
            self.scroll_to_element_with_offset(element_TnC, 200)
            time.sleep(1)

            self.wait.until(EC.element_to_be_clickable(self.negara_field)).click()
            self.wait.until(EC.visibility_of_element_located(self.negara_field_input)).send_keys("INDONESIA")
            self.wait.until(EC.element_to_be_clickable(self.negara_field_option_id)).click()
            

            self.wait.until(EC.element_to_be_clickable(self.provinsi_field)).click()
            self.wait.until(EC.visibility_of_element_located(self.provinsi_field_input)).send_keys("JAWA TIMUR")
            self.wait.until(EC.element_to_be_clickable(self.provinsi_field_option)).click()

            self.wait.until(EC.element_to_be_clickable(self.city_field)).click()
            self.wait.until(EC.visibility_of_element_located(self.city_field_input)).send_keys("MALANG")
            self.wait.until(EC.element_to_be_clickable(self.city_field_option)).click()

            self.wait.until(EC.visibility_of_element_located(self.postcode_field)).send_keys(postcode)

            self.wait.until(EC.element_to_be_clickable(self.TnC_checkbox)).click()
            self.wait.until(EC.element_to_be_clickable(self.selanjutnya_button)).click()

    def get_success_message(self):
        return self.wait.until(
        EC.visibility_of_element_located(self.success_message)
            ).text  
    
    def get_username(self):
        element = self.wait.until(EC.visibility_of_element_located(self.username_getter))
        self.scroll_to_element_with_offset(element, 200)
        username_text = element.get_attribute("value")
        
        print(f"Username: {username_text}")
        return username_text
    
    def get_password(self):
        tombol_mata = self.wait.until(EC.presence_of_element_located(self.password_show_button))
        self.driver.execute_script("arguments[0].click();", tombol_mata)
        element = self.wait.until(EC.visibility_of_element_located(self.password_getter))
        password_text = element.get_attribute("value")
        
        print(f"Password: {password_text}")
        return password_text
    
    def click_login(self):
        login_button = self.wait.until(EC.visibility_of_element_located(self.login_button))
        self.driver.execute_script("arguments[0].click();", login_button)

    def verify_login_successful(self):
        return self.wait.until(
            EC.visibility_of_element_located(self.dashboard_text)
        ).is_displayed()
    
    def user_logout(self):
        self.wait.until(EC.element_to_be_clickable(self.logout_button)).click()     
    
