import requests

from checks.http_check import check_http
import pytest

class FakeElapsed:
    def total_seconds(self):
        return 0.123


class FakeResponse:
    def __init__(self, status_code):
        self.status_code = status_code
        self.elapsed = FakeElapsed()

@pytest.mark.unit
def test_check_http_success(monkeypatch):
    def fake_get(url, timeout):
        return FakeResponse(status_code=200)

    monkeypatch.setattr(requests, "get", fake_get)

    result = check_http("https://example.com")

    assert result.success is True
    assert result.name == "HTTP"
    assert result.details["url"] == "https://example.com"
    assert result.details["status_code"] == 200
    assert result.details["expected_status"] == 200
    assert result.details["response_time_ms"] == 123

@pytest.mark.unit
def test_check_http_unexpected_status(monkeypatch):
    def fake_get(url, timeout):
        return FakeResponse(status_code=404)

    monkeypatch.setattr(requests, "get", fake_get)

    result = check_http("https://example.com", expected_status=200)

    assert result.success is False
    assert result.name == "HTTP"
    assert result.details["url"] == "https://example.com"
    assert result.details["status_code"] == 404
    assert result.details["expected_status"] == 200
    assert result.details["response_time_ms"] == 123

@pytest.mark.unit
def test_check_http_request_exception(monkeypatch):
    def fake_get(url, timeout):
        raise requests.RequestException("Connection error")

    monkeypatch.setattr(requests, "get", fake_get)

    result = check_http("https://example.com")

    assert result.success is False
    assert result.name == "HTTP"
    assert result.details["url"] == "https://example.com"
    assert "Connection error" in result.details["error"]