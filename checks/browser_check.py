from playwright.sync_api import TimeoutError as PlaywrightTimeoutError
from playwright.sync_api import sync_playwright

from utils.result import CheckResult


def check_browser(
    url: str,
    expected_text: str | None = None,
    timeout: float = 10.0,
) -> CheckResult:
    timeout_ms = int(timeout * 1000)

    try:
        with sync_playwright() as playwright:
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

            browser.close()

            return CheckResult(
                name="Browser",
                success=True,
                message=f"Browser check passed for {url}",
                details=details,
            )

    except PlaywrightTimeoutError as error:
        return CheckResult(
            name="Browser",
            success=False,
            message=f"Browser check timed out for {url}",
            details={
                "url": url,
                "error": str(error),
                "timeout_ms": timeout_ms,
            },
        )

    except Exception as error:
        return CheckResult(
            name="Browser",
            success=False,
            message=f"Browser check failed for {url}",
            details={
                "url": url,
                "error": str(error),
            },
        )