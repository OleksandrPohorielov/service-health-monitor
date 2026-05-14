import argparse
import sys
import json

from checks.browser_check import check_browser
from checks.dns_check import check_dns
from checks.tcp_check import check_tcp_port
from checks.http_check import check_http
from checks.browser_check import check_browser


def parse_arguments():
    parser = argparse.ArgumentParser(description="Service health monitoring CLI tool")

    parser.add_argument("--host", help="Host or domain name to check")
    parser.add_argument("--port", type=int, help="TCP port to check")
    parser.add_argument("--url", help="HTTP or HTTPS URL to check")
    parser.add_argument(
        "--expected-status",
        type=int,
        default=200,
        help="Expected HTTP status code",
    )
    parser.add_argument(
        "--timeout",
        type=float,
        default=5.0,
        help="Request timeout in seconds",
    )
    parser.add_argument(
        "--json",
        action="store_true",
        help="Print results in JSON format",
    )
    parser.add_argument(
    "--browser-check",
    action="store_true",
    help="Run browser-level availability check using Playwright",
    )

    parser.add_argument(
        "--expect-text",
        help="Text expected to be visible on the page during browser check",
    )
    return parser.parse_args()


def print_result(result):
    status = "OK" if result.success else "FAIL"

    print(f"[{status}] {result.message}")

    if result.details:
        for key, value in result.details.items():
            print(f"  - {key}: {value}")

def result_to_dict(result):
    return {
        "name": result.name,
        "success": result.success,
        "message": result.message,
        "details": result.details,
    }

def print_json_report(results):
    overall_status = "OK" if all(result.success for result in results) else "FAIL"

    report = {
        "overall_status": overall_status,
        "checks": [result_to_dict(result) for result in results],
    }

    print(json.dumps(report, indent=2))


def main():
    args = parse_arguments()
    results = []

    if args.host:
        dns_result = check_dns(args.host)
        results.append(dns_result)

        if dns_result.success and args.port:
            tcp_result = check_tcp_port(
                args.host,
                args.port,
                timeout=args.timeout,
            )
            results.append(tcp_result)

    if args.url:
        http_result = check_http(
            args.url,
            expected_status=args.expected_status,
            timeout=args.timeout,
        )
        results.append(http_result)

    if args.url and args.browser_check:
        browser_result = check_browser(
            args.url,
            expected_text=args.expect_text,
            timeout=args.timeout,
        )
        results.append(browser_result)

    if not results:
        print("Error: specify at least --host or --url to run a health check.", file=sys.stderr)
        return 1

    all_successful = all(result.success for result in results)

    if args.json:
        print_json_report(results)
    else:
        print("\nService Health Check Report\n")

        for result in results:
            print_result(result)

        if all_successful:
            print("\nOverall result: OK")
        else:
            print("\nOverall result: FAIL")

    return 0 if all_successful else 1


if __name__ == "__main__":
    sys.exit(main())