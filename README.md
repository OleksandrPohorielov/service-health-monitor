# Service Health Monitor

A Python CLI tool for checking service availability on different levels: DNS, TCP port, HTTP response, and browser page load.

The project was created as a portfolio project to practice Python scripting, basic networking, HTTP checks, Playwright browser automation, and automated testing with pytest.

## Features

- DNS resolution check
- TCP port availability check
- HTTP/HTTPS status code check
- HTTP response time measurement
- Browser-level page availability check with Playwright
- Expected text validation on a web page
- Screenshot capture on browser check failure
- JSON output for automation
- Clear terminal output
- Exit codes for scripting and CI usage
- Unit tests with pytest
- GitHub Actions workflow

## Technologies Used

- Python
- socket
- requests
- argparse
- Playwright
- pytest
- Git
- GitHub Actions

## Project Structure

```text
service-health-monitor/
├── healthcheck.py
├── checks/
│   ├── __init__.py
│   ├── dns_check.py
│   ├── tcp_check.py
│   ├── http_check.py
│   └── browser_check.py
├── utils/
│   ├── __init__.py
│   └── result.py
├── tests/
│   ├── __init__.py
│   ├── test_dns_check.py
│   ├── test_tcp_check.py
│   ├── test_http_check.py
│   └── test_cli.py
├── requirements.txt
├── pytest.ini
├── README.md
├── .gitignore
└── .github/
    └── workflows/
        └── tests.yml
```

## Installation

Clone the repository:

```bash
git clone https://github.com/OleksandrPohorielov/service-health-monitor.git
cd service-health-monitor
```

Create a virtual environment:

```bash
python -m venv .venv
```

Activate the virtual environment.

For Windows PowerShell:

```powershell
.\.venv\Scripts\Activate.ps1
```

For macOS/Linux:

```bash
source .venv/bin/activate
```

Install dependencies:

```bash
python -m pip install -r requirements.txt
```

Install Playwright browser:

```bash
python -m playwright install chromium
```

## Usage

### DNS check

```bash
python healthcheck.py --host google.com
```

Example output:

```text
Service Health Check Report

[OK] DNS resolved: google.com -> 142.250.xxx.xxx
  - host: google.com
  - ip: 142.250.xxx.xxx

Overall result: OK
```

### TCP port check

```bash
python healthcheck.py --host google.com --port 443
```

Example output:

```text
Service Health Check Report

[OK] DNS resolved: google.com -> 142.250.xxx.xxx
[OK] TCP port 443 is open on google.com

Overall result: OK
```

### HTTP check

```bash
python healthcheck.py --url https://example.com
```

Example output:

```text
Service Health Check Report

[OK] HTTP status: 200, response time: 120 ms
  - url: https://example.com
  - status_code: 200
  - expected_status: 200
  - response_time_ms: 120

Overall result: OK
```

### Full health check

```bash
python healthcheck.py --host example.com --port 443 --url https://example.com
```

This runs DNS, TCP, and HTTP checks together.

### Browser check with Playwright

```bash
python healthcheck.py --url https://example.com --browser-check
```

This opens the page in a headless Chromium browser and checks that the page can be loaded.

### Browser check with expected text

```bash
python healthcheck.py --url https://example.com --browser-check --expect-text "Example Domain"
```

If the expected text is not found, the check fails.

### Screenshot on browser failure

When a browser check fails, the tool saves a screenshot to:

```text
artifacts/screenshots/
```

The `artifacts/` folder is ignored by Git because screenshots are generated files.

### JSON output

```bash
python healthcheck.py --url https://example.com --json
```

Example output:

```json
{
  "overall_status": "OK",
  "checks": [
    {
      "name": "HTTP",
      "success": true,
      "message": "HTTP status: 200, response time: 120 ms",
      "details": {
        "url": "https://example.com",
        "status_code": 200,
        "expected_status": 200,
        "response_time_ms": 120
      }
    }
  ]
}
```

## Exit Codes

The tool returns exit codes that can be used in scripts or CI pipelines.

```text
0 = all selected checks passed
1 = one or more checks failed
```

Example:

```bash
python healthcheck.py --url https://example.com
echo $?
```

PowerShell:

```powershell
python healthcheck.py --url https://example.com
$LASTEXITCODE
```

## Running Tests

Run all tests:

```bash
python -m pytest
```

Run unit tests:

```bash
python -m pytest -m unit
```

Run CLI tests:

```bash
python -m pytest -m cli
```

## GitHub Actions

The project includes a GitHub Actions workflow that runs tests automatically on:

- push to the `main` branch
- pull requests to the `main` branch
- manual workflow dispatch

The workflow installs Python dependencies, installs the Playwright Chromium browser, and runs the pytest test suite.

## What This Project Demonstrates

- Python CLI development
- Basic networking knowledge
- DNS resolution
- TCP port checks
- HTTP status code validation
- Response time measurement
- Browser automation with Playwright
- JSON reporting
- Error handling
- Exit codes
- Unit testing with pytest
- GitHub Actions CI setup

## Future Improvements

- Add support for checking multiple targets from a config file
- Add retry logic
- Add response time thresholds
- Add HTML report generation
- Add Docker support
- Add scheduled monitoring mode
- Add Slack or email notifications

## Project Status

Completed as a personal Python automation portfolio project.