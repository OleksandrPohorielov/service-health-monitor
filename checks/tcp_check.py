import socket  
from utils.result import CheckResult

def check_tcp_port(host: str, port: int, timeout: float = 3.0) -> CheckResult:
    try:
        with socket.create_connection((host, port), timeout=timeout):
            return CheckResult(
                name="TCP",
                success=True,
                message=f"TCP port {port} is open on {host}",
                details={"host": host, "port": port},
            )
    except (socket.timeout, ConnectionRefusedError, OSError) as error:
        return CheckResult(
            name="TCP",
            success=False,
            message=f"TCP port {port} is not open on {host}",
            details={"host": host, "port": port, "error": str(error)},
        )