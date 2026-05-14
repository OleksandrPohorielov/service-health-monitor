import sys

import healthcheck
from healthcheck import main
from utils.result import CheckResult

import pytest

@pytest.mark.cli
def test_main_returns_1_when_no_arguments(monkeypatch):
    monkeypatch.setattr(sys, "argv", ["healthcheck.py"])

    exit_code = main()

    assert exit_code == 1

@pytest.mark.cli
def test_main_returns_0_when_checks_pass(monkeypatch):
    monkeypatch.setattr(sys, "argv", ["healthcheck.py", "--host", "example.com"])

    def fake_check_dns(host):
        return CheckResult(
            name="DNS",
            success=True,
            message="DNS resolved successfully",
            details={"host": host, "ip": "93.184.216.34"},
        )

    monkeypatch.setattr(healthcheck, "check_dns", fake_check_dns)

    exit_code = main()

    assert exit_code == 0

@pytest.mark.cli
def test_main_returns_1_when_check_fails(monkeypatch):
    monkeypatch.setattr(sys, "argv", ["healthcheck.py", "--host", "bad-domain.test"])

    def fake_check_dns(host):
        return CheckResult(
            name="DNS",
            success=False,
            message="DNS failed",
            details={"host": host, "error": "Name not found"},
        )

    monkeypatch.setattr(healthcheck, "check_dns", fake_check_dns)

    exit_code = main()

    assert exit_code == 1