
#Pre-requisite for Asynchronus execution
#instal pytest-asyncio
#command: pip install pytest-asyncio
# #from playwright.sync_api import Page, expect
from playwright.async_api import Page, expect, async_playwright
import pytest

@pytest.mark.asyncio

async def test_verifyPageUrl():

    async with async_playwright() as p:
        browser = await p.chromium.launch(headless=False)
        mypage = await browser.new_page()
        await mypage.goto("https://www.google.com") #passed URL
        await expect(mypage).to_have_url("https://www.google.com/")  #expected URL assertion