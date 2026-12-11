"""
Real screenshots lene ke liye (optional).
Setup (ek baar):
    pip install playwright
    playwright install chromium
Run:
    python screenshots.py
Ye images/ folder ke placeholder images ko asli website screenshots se replace kar dega.
README mein koi change nahi karna padega.
"""
import os
from playwright.sync_api import sync_playwright

SITES = [
 "acf-usa.org","bishopshill.com","leipersfork.com","elebratehebrew2024.com","gastonscatering.com",
 "dnbending.com","christabelllc.co","tendrepress.com","exopermaculture.com","manandculture.com",
 "twasilverwings.com","greenacresvillage.org","airbornetrampoline.ca","dynamicsecurities.ca",
 "schlafly.com","firststrikecharters.com","mcgbiomarkers.com","swimmersbyjessica.com","neurospicyandflying.blog",
]
os.makedirs("images", exist_ok=True)
with sync_playwright() as p:
    browser = p.chromium.launch()
    page = browser.new_page(viewport={"width": 1280, "height": 800})
    for dom in SITES:
        out = f"images/{dom.replace('.', '-')}.png"
        try:
            page.goto("https://" + dom, wait_until="networkidle", timeout=45000)
            page.wait_for_timeout(2000)
            page.screenshot(path=out)
            print("OK  ", dom)
        except Exception as e:
            print("FAIL", dom, "(placeholder rakha gaya)")
    browser.close()
