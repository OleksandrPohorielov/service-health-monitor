from datetime import datetime
from pathlib import Path

from playwright.sync_api import TimeoutError as PlaywrightTimeoutError
from playwright.sync_api import sync_playwright

from utils.result import CheckResult


def build_screenshot_path() -> Path:
    screenshots_dir = Path("artifacts") / "screenshots"
    screenshots_dir.mkdir(parents=True, exist_ok=True)

    timestamp = datetime.now().strftime("%Y-%m-%d_%H-%M-%S")
    return screenshots_dir / f"browser_failure_{timestamp}.png"


def save_screenshot(page) -> str | None:
    if page is None:
        return None

    screenshot_path = build_screenshot_path()
    page.screenshot(path=str(screenshot_path), full_page=True)

    return str(screenshot_path)


def check_browser(
    url: str,
    expected_text: str | None = None,
    timeout: float = 10.0,
) -> CheckResult:
    timeout_ms = int(timeout * 1000)

    playwright = None
    browser = None
    page = None

    try:
        playwright = sync_playwright().start()
        browser = playwright.chromium.launch(headless=True)
        page = browser.new_page()

        page.goto(url, wait_until="domcontentloaded", timeout=timeout_ms)
        title = page.title()

        details = {
            "url": url,
            "title": title,
            "timeout_ms": timeout_ms,
        }

        if expected_text:
            page.get_by_text(expected_text).first.wait_for(timeout=timeout_ms)
            details["expected_text"] = expected_text

        return CheckResult(
            name="Browser",
            success=True,
            message=f"Browser check passed for {url}",
            details=details,
        )

    except PlaywrightTimeoutError as error:
        details = {
            "url": url,
            "error": str(error),
            "timeout_ms": timeout_ms,
        }

        screenshot = save_screenshot(page)
        if screenshot:
            details["screenshot"] = screenshot

        return CheckResult(
            name="Browser",
            success=False,
            message=f"Browser check timed out for {url}",
            details=details,
        )

    except Exception as error:
        details = {
            "url": url,
            "error": str(error),
        }

        screenshot = save_screenshot(page)
        if screenshot:
            details["screenshot"] = screenshot

        return CheckResult(
            name="Browser",
            success=False,
            message=f"Browser check failed for {url}",
            details=details,
        )

    finally:
        if browser:
            browser.close()

        if playwright:
            playwright.stop()