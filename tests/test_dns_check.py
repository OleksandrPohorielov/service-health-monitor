import socket

from checks.dns_check import check_dns
import pytest
@pytest.mark.unit
def test_check_dns_success(monkeypatch):
    def fake_gethostbyname(host):
        return "93.184.216.34"

    monkeypatch.setattr(socket, "gethostbyname", fake_gethostbyname)

    result = check_dns("example.com")

    assert result.success is True
    assert result.name == "DNS"
    assert result.details["host"] == "example.com"
    assert result.details["ip"] == "93.184.216.34"

@pytest.mark.unit
def test_check_dns_failure(monkeypatch):
    def fake_gethostbyname(host):
        raise socket.gaierror("Name or service not known")

    monkeypatch.setattr(socket, "gethostbyname", fake_gethostbyname)

    result = check_dns("nonexistent.domain")

    assert result.success is False
    assert result.name == "DNS"
    assert result.details["host"] == "nonexistent.domain"
    assert "Name or service not known" in result.details["error"]