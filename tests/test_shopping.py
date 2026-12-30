from playwright.sync_api import Page, expect


def add_backpack(page: Page):
    page.locator("#add-to-cart-sauce-labs-backpack").click()


def test_add_to_cart(shop: Page):
    add_backpack(shop)
    expect(shop.locator(".shopping_cart_badge")).to_have_text("1")


def test_remove_from_cart(shop: Page):
    add_backpack(shop)
    shop.locator("#remove-sauce-labs-backpack").click()
    expect(shop.locator(".shopping_cart_badge")).to_have_count(0)


def test_sort_price_low_to_high(shop: Page):
    shop.locator(".product_sort_container").select_option("lohi")
    texts = shop.locator(".inventory_item_price").all_inner_texts()
    prices = [float(t.lstrip("$")) for t in texts]
    assert prices and prices == sorted(prices)


def test_complete_checkout(shop: Page):
    add_backpack(shop)
    shop.locator(".shopping_cart_link").click()
    shop.locator("#checkout").click()
    shop.locator("#first-name").fill("Test")
    shop.locator("#last-name").fill("User")
    shop.locator("#postal-code").fill("560001")
    shop.locator("#continue").click()
    shop.locator("#finish").click()
    expect(shop.locator(".complete-header")).to_have_text("Thank you for your order!")


def test_logout(shop: Page):
    shop.locator("#react-burger-menu-btn").click()
    shop.locator("#logout_sidebar_link").click()
    expect(shop.locator("#login-button")).to_be_visible()