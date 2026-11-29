import re
from unicodedata import name

import pytest
from playwright.sync_api import Page, expect
from pytest_playwright.pytest_playwright import page

from conftest import RUANG, WARTICKET

@pytest.mark.smoke
def test_judul_beranda(warticket: Page) -> None:
    # Modul 1: contoh test yang sudah hijau. Tambahkan test-mu di file baru di folder tests/.
    warticket.goto(f"{WARTICKET}?ruang={RUANG}" if RUANG else WARTICKET)
    expect(warticket).to_have_title(re.compile("WarTicket"))


def test_buka_detail_konser(warticket: Page) -> None:
    # Arrange: beranda sudah terbuka lewat fixture warticket
    # Act: klik kartu konser
    warticket.get_by_test_id("konser-lentera-akustik").click()
    # Assert: halaman detail menampilkan judul konser
    expect(warticket.get_by_role("heading", level=1)).to_have_text("Lentera Akustik Night")

def test_login(warticket: Page) -> None:
    # Arrange: beranda sudah terbuka lewat fixture warticket
    # Act: masuk ke halaman login
    # Klik button masuk
    warticket.get_by_label("Masuk").click()
    expect(warticket.get_by_role("heading", level=1)).to_have_text("Masuk")

    warticket.get_by_test_id("inputLoginEmail").click()
    warticket.get_by_test_id("inputLoginEmail").fill("budi@warticket.test")
    warticket.get_by_test_id("inputLoginPassword").click()
    warticket.get_by_test_id("inputLoginPassword").fill("Budi12345")
    warticket.get_by_test_id("btnLoginSubmit").click()
    expect(warticket.get_by_test_id("btnHeaderProfile")).to_have_text("Budi")

def test_jumlah_tiket(warticket: Page) -> None:

    warticket.get_by_test_id("konser-lentera-akustik").click()
    warticket.get_by_test_id("kategori-lesehan").click()
    warticket.get_by_role("radio", name="Lesehan Sisa 20 Area Karpet").check()
    harga = int(warticket.get_by_test_id("kategori-lesehan").locator("input").get_attribute("data-harga"))

    warticket.get_by_test_id("inputCheckoutQuantity").click()
    warticket.get_by_test_id("inputCheckoutQuantity").fill("2")

    expect(warticket.get_by_test_id("txtCheckoutTotal")).to_have_text(f"Rp{harga * 2:,}".replace(",", "."))

def test_checkout(warticket: Page) -> None:
    warticket.get_by_test_id("btnHeaderLogin").click()
    warticket.get_by_test_id("inputLoginEmail").click()
    warticket.get_by_test_id("inputLoginEmail").fill("budi@warticket.test")
    warticket.get_by_test_id("inputLoginPassword").click()
    warticket.get_by_test_id("inputLoginPassword").fill("Budi12345")
    warticket.get_by_test_id("btnLoginSubmit").click()
    expect(warticket.get_by_test_id("btnHeaderProfile")).to_have_text("Budi", timeout=10000)
    warticket.get_by_test_id("inputHomeSearch").click()
    warticket.get_by_test_id("inputHomeSearch").fill("Lentera")
    warticket.get_by_test_id("konser-lentera-akustik").click()
    warticket.get_by_test_id("kategori-reguler").click()
    harga = int(warticket.get_by_test_id("kategori-reguler").locator("input").get_attribute("data-harga"))

    warticket.get_by_test_id("inputCheckoutQuantity").click()
    warticket.get_by_test_id("inputCheckoutQuantity").fill("2")
    expect(warticket.get_by_test_id("txtCheckoutTotal")).to_have_text(f"Rp{harga * 2:,}".replace(",", "."))

    warticket.get_by_test_id("btnCheckoutSubmit").click()

    pesan_sukses = warticket.get_by_test_id("txtCheckoutSuccess")

    # Mengambil kode pesanan
    match = re.search(r"WT-\d+", pesan_sukses.inner_text())
    warticket.get_by_role("link", name="Lihat Pesanan Saya →").click()

    warticket.get_by_test_id("btnOrderPay").click()

    expect(warticket.get_by_test_id("pesanan-" + match.group())).to_contain_text("Lunas", timeout=10_000)

def test_login_negative(warticket: Page) -> None:
    # Arrange: beranda sudah terbuka lewat fixture warticket
    # Act: masuk ke halaman login
    # Klik button masuk
    warticket.get_by_label("Masuk").click()

    warticket.get_by_test_id("inputLoginEmail").click()
    warticket.get_by_test_id("inputLoginEmail").fill("budi@warticket.test")
    warticket.get_by_test_id("inputLoginPassword").click()
    warticket.get_by_test_id("inputLoginPassword").fill("asdasd")
    warticket.get_by_test_id("btnLoginSubmit").click()
    expect(warticket.get_by_test_id("txtLoginError")).to_have_text("Email atau kata sandi salah.")
    expect(warticket.get_by_role("link", name="Masuk")).to_be_visible()
