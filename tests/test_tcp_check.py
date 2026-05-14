import socket

from checks.tcp_check import check_tcp_port
import pytest

class FakeConnection:
    def __enter__(self):
        return self

    def __exit__(self, exc_type, exc_value, traceback):
        pass

@pytest.mark.unit
def test_check_tcp_port_success(monkeypatch):
    def fake_create_connection(address, timeout):
        return FakeConnection()

    monkeypatch.setattr(socket, "create_connection", fake_create_connection)

    result = check_tcp_port("example.com", 443)

    assert result.success is True
    assert result.name == "TCP"
    assert result.details["host"] == "example.com"
    assert result.details["port"] == 443

@pytest.mark.unit
def test_check_tcp_port_failure(monkeypatch):
    def fake_create_connection(address, timeout):
        raise OSError("Connection refused")

    monkeypatch.setattr(socket, "create_connection", fake_create_connection)

    result = check_tcp_port("example.com", 443)

    assert result.success is False
    assert result.name == "TCP"
    assert result.details["host"] == "example.com"
    assert result.details["port"] == 443
    assert "Connection refused" in result.details["error"]