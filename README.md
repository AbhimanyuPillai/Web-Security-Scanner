# Web-Security-Scanner
A final project for CS50P. This Python-based command-line tool performs a basic security audit of websites by checking for HTTPS, critical security headers, and common administrative paths. It is designed to be a simple, yet robust, tool for a cybersecurity professional.

Video Demo: (https://youtu.be/QpWjso8lijI)

Description
This project is a Python-based command-line tool designed to perform a basic security audit of websites. As a part of my journey to become a SOC analyst, this tool automates the process of checking for common web vulnerabilities and misconfigurations that could expose a website to attackers. It works by inspecting a website's protocols, headers, and known file paths to quickly assess its security posture.

This project was built using the requests library in Python, which allowed me to handle HTTP requests efficiently and analyze the responses from web servers. It is a practical example of how Python can be used for security analysis and automation.

Key Features
Flexible Input: The tool is designed to be versatile, accepting a single URL directly from the command line or a text file containing a list of multiple URLs, making it suitable for both quick checks and bulk scans.

Protocol Check: It automatically verifies that a website is using the secure HTTPS protocol, a fundamental layer of web security that encrypts all communication between the user and the server.

Security Header Analysis: The scanner checks for the presence of critical security headers, such as X-Frame-Options (to prevent clickjacking attacks) and Strict-Transport-Security (to enforce HTTPS connections).

Vulnerable Path Discovery: It performs a basic directory scan for common administrative or sensitive file paths (e.g., /admin, /login, /robots.txt). If a path returns a status code other than 404 (Not Found), it is flagged for further inspection.

Clear Reporting: For each URL, the tool provides a user-friendly, formatted report of all security checks, clearly stating whether each check PASSED or FAILED.

How to Use
To use this tool, you must have Python 3 and the necessary libraries installed. You can install the dependencies by running the following command:

pip install -r requirements.txt

The requirements.txt file should contain requests and pytest.

1. Single URL Scan
To scan a single URL, provide the URL as a command-line argument.

python project.py https://www.google.com

2. Multiple URL Scan
To scan multiple URLs, create a text file (e.g., websites.txt) with one URL per line, then provide the file name as a command-line argument.

python project.py websites.txt

The program will then perform the security checks on all the URLs in the file and provide a detailed report.







