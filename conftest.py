import pytest
from playwright.sync_api import Page

WARTICKET = "https://padepokanqa.com/warticket"
RUANG = "pmtnv6sc33cc"  # ruang pribadimu (mode Bersih/Regresi diatur di Automation Testing)


@pytest.fixture
def warticket(page: Page) -> Page:
    """Membuka beranda WarTicket di ruang latihanmu."""
    page.goto(f"{WARTICKET}?ruang={RUANG}" if RUANG else WARTICKET, wait_until="domcontentloaded",
    timeout=60_000)
    return page

@pytest.fixture
def sudah_login(warticket: Page) -> Page:
    warticket.get_by_label("Masuk").click()
    warticket.get_by_test_id("inputLoginEmail").click()
    warticket.get_by_test_id("inputLoginEmail").fill("budi@warticket.test")
    warticket.get_by_test_id("inputLoginPassword").click()
    warticket.get_by_test_id("inputLoginPassword").fill("Budi12345")
    warticket.get_by_test_id("btnLoginSubmit").click()
    return warticket