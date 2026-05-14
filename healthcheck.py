import argparse
import sys

from checks.dns_check import check_dns
from checks.tcp_check import check_tcp_port
from checks.http_check import check_http


def parse_arguments():
    parser = argparse.ArgumentParser(description="Service health monitoring CLI tool")

    parser.add_argument("--host", help="Host or domain name to check")
    parser.add_argument("--port", type=int, help="TCP port to check")
    parser.add_argument("--url", help="HTTP or HTTPS URL to check")
    parser.add_argument(
        "--timeout",
        type=float,
        default=5.0,
        help="Request timeout in seconds",
    )
    parser.add_argument(
        "--expected-status",
        type=int,
        default=200,
        help="Expected HTTP status code",
    )

    return parser.parse_args()


def print_result(result):
    status = "OK" if result.success else "FAIL"

    print(f"[{status}] {result.message}")

    if result.details:
        for key, value in result.details.items():
            print(f"  - {key}: {value}")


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

    if not results:
        print("No checks were selected. Use --host, --port, or --url.")
        return 1

    print("\nService Health Check Report\n")

    for result in results:
        print_result(result)

    all_successful = all(result.success for result in results)

    if all_successful:
        print("\nOverall result: OK")
        return 0

    print("\nOverall result: FAIL")
    return 1


if __name__ == "__main__":
    sys.exit(main())