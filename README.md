# Web Testing Project: Sauce Demo

Automated end-to-end tests for the practice shop https://www.saucedemo.com,
written with Python, pytest and Playwright.

## Setup (Windows, VS Code terminal)

    python -m venv venv
    venv\Scripts\activate
    pip install -r requirements.txt
    playwright install chromium

If activation is blocked in PowerShell, use Command Prompt instead.

## Run

    pytest --headed

Open `report.html` afterwards to see the results.

## Test cases

| Area     | Case                                        |
|----------|---------------------------------------------|
| Login    | Valid user reaches the product page         |
| Login    | Wrong password, locked user, empty username, empty password are rejected |
| Cart     | Add an item; remove an item                 |
| Products | Sort by price, low to high                  |
| Checkout | Complete an order                           |
