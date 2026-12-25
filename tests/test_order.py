import pytest
from playwright.sync_api import expect


def fill_step_1(page, name="Люся", surname="Филева",
                address="ул. Ленина, 78", metro="Чкаловская",
                phone="+79545553232"):

    page.goto("https://qa-scooter.praktikum-services.ru/order")

    if name:
        page.get_by_role("textbox", name="Имя").fill(name)
    if surname:
        page.get_by_role("textbox", name="Фамилия").fill(surname)
    if address:
        page.get_by_role("textbox", name="Адрес: куда привезти заказ").fill(address)
    if metro:
        page.get_by_role("textbox", name="Станция метро").fill(metro)
        page.get_by_text(metro).click()
    if phone:
        page.get_by_role("textbox", name="Телефон: на него позвонит курьер").fill(phone)


class TestOrder:


    def test_successful_order(self, page):
        fill_step_1(page)

        page.get_by_role("button", name="Далее").click()

        page.get_by_placeholder("Когда привезти самокат").click()
        page.locator(".react-datepicker").get_by_text("17", exact=True).click()

        page.get_by_text("Срок аренды").click()
        page.get_by_role("option", name="трое суток").click()

        page.get_by_role("checkbox", name="чёрный жемчуг").check()

        page.get_by_role("textbox", name="Комментарий для курьера").fill("Помогите")

        page.get_by_role("button", name="Заказать").last.click()

        expect(page.get_by_text("Хотите оформить заказ?")).to_be_visible()
        page.get_by_role("button", name="Да", exact=True).click()

        expect(page.get_by_text("Заказ оформлен")).to_be_visible()

    def test_empty_required_field(self, page):
    
        fill_step_1(page, name=None)
    
        page.get_by_role("button", name="Далее").click()
        
        expect(page.get_by_text("Введите корректное имя")).to_be_visible()
    
    def test_invalid_phone_format(self, page):
    
        fill_step_1(page, phone="7954abc3232")
    
        page.get_by_role("button", name="Далее").click()
        
        expect(page.get_by_text("Введите корректный номер")).to_be_visible()
