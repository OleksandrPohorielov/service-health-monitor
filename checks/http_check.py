import requests

from utils.result import CheckResult


def check_http(url: str, expected_status: int = 200, timeout: float = 5.0) -> CheckResult:
    try:
        response = requests.get(url, timeout=timeout)
        response_time_ms = round(response.elapsed.total_seconds() * 1000)

        success = response.status_code == expected_status

        if success:
            message = (
                f"HTTP status: {response.status_code}, "
                f"response time: {response_time_ms} ms"
            )
        else:
            message = (
                f"Unexpected HTTP status: {response.status_code}, "
                f"expected: {expected_status}, "
                f"response time: {response_time_ms} ms"
            )

        return CheckResult(
            name="HTTP",
            success=success,
            message=message,
            details={
                "url": url,
                "status_code": response.status_code,
                "expected_status": expected_status,
                "response_time_ms": response_time_ms,
            },
        )

    except requests.RequestException as error:
        return CheckResult(
            name="HTTP",
            success=False,
            message=f"HTTP request failed for {url}",
            details={
                "url": url,
                "error": str(error),
            },
        )