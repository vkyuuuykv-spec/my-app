"""
Naver Blog Automation Script
Uses Playwright for browser automation.

Install dependencies:
    pip install playwright python-dotenv
    playwright install chromium
"""

import asyncio
import os
from dataclasses import dataclass
from pathlib import Path

from dotenv import load_dotenv
from playwright.async_api import async_playwright, Page

load_dotenv()


@dataclass
class BlogPost:
    title: str
    content: str
    tags: list[str] = None
    category: str = None


class NaverBlogAutomation:
    LOGIN_URL = "https://nid.naver.com/nidlogin.login"
    BLOG_WRITE_URL = "https://blog.naver.com/PostWriteForm.naver"

    def __init__(self, headless: bool = False):
        self.headless = headless
        self.username = os.getenv("NAVER_USERNAME")
        self.password = os.getenv("NAVER_PASSWORD")
        if not self.username or not self.password:
            raise ValueError("Set NAVER_USERNAME and NAVER_PASSWORD in .env file")

    async def _login(self, page: Page) -> None:
        await page.goto(self.LOGIN_URL)

        # Use keyboard input to bypass bot detection
        await page.click("#id")
        await page.keyboard.type(self.username, delay=80)
        await page.click("#pw")
        await page.keyboard.type(self.password, delay=80)
        await page.click(".btn_login")

        # Wait for redirect after login
        await page.wait_for_url(lambda url: "nid.naver.com" not in url, timeout=15000)
        print(f"Logged in as {self.username}")

    async def post(self, post: BlogPost) -> str:
        """Publish a blog post. Returns the URL of the published post."""
        async with async_playwright() as p:
            browser = await p.chromium.launch(headless=self.headless)
            context = await browser.new_context(
                user_agent=(
                    "Mozilla/5.0 (Windows NT 10.0; Win64; x64) "
                    "AppleWebKit/537.36 (KHTML, like Gecko) "
                    "Chrome/120.0.0.0 Safari/537.36"
                )
            )
            page = await context.new_page()

            try:
                await self._login(page)
                await self._write_post(page, post)
                post_url = page.url
                print(f"Post published: {post_url}")
                return post_url
            finally:
                await browser.close()

    async def _write_post(self, page: Page, post: BlogPost) -> None:
        await page.goto(self.BLOG_WRITE_URL)
        await page.wait_for_load_state("networkidle")

        # The editor loads in an iframe
        frame = page.frame_locator("iframe#mainFrame")

        # Title
        title_input = frame.locator("#titleArea")
        await title_input.click()
        await title_input.fill(post.title)

        # Content (Smart Editor 3 uses contenteditable div)
        content_area = frame.locator(".se-content")
        await content_area.click()
        await page.keyboard.type(post.content, delay=30)

        # Tags
        if post.tags:
            tag_input = frame.locator("#tag_input")
            if await tag_input.is_visible():
                for tag in post.tags:
                    await tag_input.fill(tag)
                    await page.keyboard.press("Enter")

        # Publish
        publish_btn = frame.locator("button.publish_btn, button[data-action='publish']")
        await publish_btn.click()

        # Confirm publish dialog if it appears
        confirm = page.locator("button.confirm_btn, .btn_publish_confirm")
        if await confirm.is_visible(timeout=3000):
            await confirm.click()

        await page.wait_for_load_state("networkidle")


async def main():
    bot = NaverBlogAutomation(headless=False)

    post = BlogPost(
        title="자동화 테스트 포스트",
        content="이 글은 Python 자동화 스크립트로 작성되었습니다.\n\nPlaywright를 활용한 네이버 블로그 자동 포스팅 예시입니다.",
        tags=["자동화", "Python", "Playwright"],
    )

    url = await bot.post(post)
    print(f"Done: {url}")


if __name__ == "__main__":
    asyncio.run(main())
