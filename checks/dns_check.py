import socket

from utils.result import CheckResult



def check_dns(host: str) -> CheckResult:
    try:
        ip = socket.gethostbyname(host)

        return CheckResult(
            name="DNS",
            success=True,
            message=f"DNS resolved: {host} -> {ip}",
            details={"host": host, "ip": ip},
        )

    except socket.gaierror as error:
        return CheckResult(
            name="DNS",
            success=False,
            message=f"DNS resolution failed for {host}",
            details={"host": host, "error": str(error)},
        )