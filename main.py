from fastapi import FastAPI, Request
from fastapi.staticfiles import StaticFiles
from fastapi.templating import Jinja2Templates
from playwright.async_api import async_playwright
import os
import time

### FLASK
app = FastAPI()
app.mount("/static", StaticFiles(directory="static"), name="static")
templates = Jinja2Templates(directory="templates")

@app.get("/")
async def home(request: Request):
    # balance = await getBalance()
    return templates.TemplateResponse(
        request=request,
        name="index.html",
        context={
            
        }
    )
    # return {"balance": balance}

### Playwright
@app.post("/api/getBalance")
async def getBalance():
    bank_card_id = "5545494"
    bank_username = "marta5545"
    bank_password = "Ytrewq77p."
    USER_DATA_DIR = os.path.join(os.getcwd(), "playwright_session")
    async with async_playwright() as p:
        # Launch persistent Firefox context (saves session like your Selenium profile)
        browser = await p.chromium.launch_persistent_context(
            user_data_dir=USER_DATA_DIR,
            headless=True,
            viewport={"width": 400, "height": 400}
        )
        page = await browser.new_page()

        await page.goto("https://tesoroenlinea.bt.com.ve/lg")
        await page.locator("button[class='btn-close']").click(timeout=10000)
        # Card in and username
        await page.locator("input[placeholder='Documento']").fill(bank_card_id)
        await page.locator("input[placeholder='Nombre de usuario']").fill(bank_username)
        await page.locator(".botones button").first.click(timeout=10000)
        # Password
        await page.locator("input[name='password']").fill(bank_password)
        await page.locator(".botones button").first.click(timeout=10000)
        # Get balance
        bank_balance = await page.locator("h4.saldoDisp").inner_text()
        # Close session
        await page.locator(".btn-tesoro-rojo.cmdCloseS").click(timeout=10000)
        await page.locator(".swal2-actions .swal2-confirm").click(timeout=10000)
        await browser.close()
        return bank_balance
        # Keep open to watch (or context.close() to finish)
        # time.sleep(3)  # Or remove for headless
        # context.close()  # Uncomment to auto-close