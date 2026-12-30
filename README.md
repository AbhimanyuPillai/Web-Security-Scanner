# Web Security Scanner
Video Demo: (https://youtu.be/QpWjso8lijI)

## Description

This project is a Python-based command-line tool designed to perform a basic security audit of websites. As a part of my journey to become a SOC analyst, this tool automates the process of checking for common web vulnerabilities and misconfigurations that could expose a website to attackers. It works by inspecting a website's protocols, headers, and known file paths to quickly assess its security posture.

This project was built using the requests library in Python, which allowed me to handle HTTP requests efficiently and analyze the responses from web servers. It is a practical example of how Python can be used for security analysis and automation.

## Key features

Flexible Input: The tool is designed to be versatile, accepting a single URL directly from the command line or a text file containing a list of multiple URLs, making it suitable for both quick checks and bulk scans.

Protocol Check: Reports whether the supplied URL starts with `https://`.

Security Header Analysis: The scanner checks for the presence of critical security headers, such as X-Frame-Options (to prevent clickjacking attacks) and Strict-Transport-Security (to enforce HTTPS connections).

Path Check: Flags common paths that return a status other than 404 for manual review. A flag alone does not establish that a path is exposed or vulnerable.

Clear Reporting: For each URL, the tool provides a user-friendly, formatted report of all security checks, clearly stating whether each check PASSED or FAILED.

## Try it from a fresh clone

Install Git and Python 3. Use the scanner on sites you own or have permission to test. The examples below use a local page shipped with the repository.

```sh
git clone https://github.com/AbhimanyuPillai/Web-Security-Scanner.git
cd Web-Security-Scanner
```

Create a virtual environment and install the dependencies.

**Windows (PowerShell)**

```powershell
python -m venv .venv
.\.venv\Scripts\python.exe -m pip install -r requirements.txt
```

**macOS or Linux**

```sh
python3 -m venv .venv
./.venv/bin/python -m pip install -r requirements.txt
```

### Start the local demo site

From the repository directory, run these commands and leave this terminal open. The server listens only on your machine and serves only the sample directory.

```sh
mkdir demo-site
cp vulnerable.html demo-site/
```

**Windows (PowerShell)**

```powershell
.\.venv\Scripts\python.exe -m http.server 8000 --bind 127.0.0.1 --directory demo-site
```

**macOS or Linux**

```sh
./.venv/bin/python -m http.server 8000 --bind 127.0.0.1 --directory demo-site
```

### Run the scanner

Open a second terminal in the repository directory. The first command checks one URL. The second reads the two local URLs in `websites.txt` and prints a report for each.

**Windows (PowerShell)**

```powershell
.\.venv\Scripts\python.exe project.py http://127.0.0.1:8000/vulnerable.html
.\.venv\Scripts\python.exe project.py websites.txt
```

**macOS or Linux**

```sh
./.venv/bin/python project.py http://127.0.0.1:8000/vulnerable.html
./.venv/bin/python project.py websites.txt
```

Each local URL should produce the following results. The demo server uses plain HTTP and omits the two headers the scanner checks.

```text
https_check: FAILED
headers_check: FAILED
vulnerable_path_found: PASSED
```

Press Ctrl+C in the server terminal when you finish.
