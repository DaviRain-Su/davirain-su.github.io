#!/usr/bin/env python3
"""Generate resume PDF from HTML using Playwright."""

import asyncio
import sys
from pathlib import Path

try:
    from playwright.async_api import async_playwright
except ImportError:
    print("Installing playwright...")
    import subprocess
    subprocess.run([sys.executable, "-m", "pip", "install", "playwright"], check=True)
    from playwright.async_api import async_playwright


async def generate_pdf(html_path: str, pdf_path: str):
    html_path = Path(html_path).resolve()
    pdf_path = Path(pdf_path).resolve()

    async with async_playwright() as p:
        browser = await p.chromium.launch()
        page = await browser.new_page(viewport={"width": 1280, "height": 900})
        await page.goto(f"file://{html_path}", wait_until="networkidle")
        await page.wait_for_timeout(1000)

        await page.pdf(
            path=str(pdf_path),
            format="A4",
            print_background=True,
            margin={"top": "20px", "bottom": "20px", "left": "20px", "right": "20px"},
        )
        await browser.close()

    print(f"PDF generated: {pdf_path}")


if __name__ == "__main__":
    html = sys.argv[1] if len(sys.argv) > 1 else "/Users/davirian/dev/active/resume-site/index.html"
    pdf = sys.argv[2] if len(sys.argv) > 2 else "/Users/davirian/dev/active/resume-site/DaviRain-Su-Resume.pdf"
    asyncio.run(generate_pdf(html, pdf))
