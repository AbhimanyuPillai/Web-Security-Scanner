# Import necessary modules
import argparse
import os
import sys
import requests
from urllib.parse import urljoin


def check_https(url):
    """Checks if a URL uses the HTTPS protocol."""
    return url.startswith("https://")


def check_headers(response):
    """Checks a response for critical security headers."""
    headers_to_check = ['X-Frame-Options', 'Strict-Transport-Security']
    return all(header in response.headers for header in headers_to_check)


def check_vulnerable_paths(url):
    """Checks a URL for common administrative and sensitive paths."""
    paths_to_check = ['/admin', '/phpmyadmin', '/.git/config', '/robots.txt', '/login']
    for path in paths_to_check:
        try:
            path_response = requests.get(urljoin(url, path), timeout=5)
            if path_response.status_code != 404:
                return True
        except requests.exceptions.RequestException:
            pass  # Ignore errors for path checks
    return False


def main():
    """Main function to handle command-line arguments and program logic."""
    parser = argparse.ArgumentParser(description="A tool to scan vulnerabilities in a website")
    parser.add_argument("user_input", metavar="FILE_or_URL", help="Takes a file or URL as input")
    args = parser.parse_args()

    urls = []

    if os.path.isfile(args.user_input):
        try:
            with open(args.user_input, "r") as file:
                for line in file:
                    line = line.strip()
                    if line:
                        urls.append(line)
        except FileNotFoundError:
            sys.exit("Error: The specified file was not found.")
    else:
        urls.append(args.user_input)

    # Perform security checks for each URL.
    for current_url in urls:
        print(f"\n--- Scanning: {current_url} ---")
        try:
            response = requests.get(current_url, timeout=10)
            response.raise_for_status()

            https_passed = check_https(current_url)
            headers_passed = check_headers(response)
            vulnerable_path_found = check_vulnerable_paths(current_url)

            # Print the final report.
            print("--- Results ---")
            print(f"https_check: {'PASSED' if https_passed else 'FAILED'}")
            print(f"headers_check: {'PASSED' if headers_passed else 'FAILED'}")
            print(f"vulnerable_path_found: {'FAILED' if vulnerable_path_found else 'PASSED'}")

        except requests.exceptions.HTTPError as e:
            print(f"Error: Website returned a bad status code. Status: {e.response.status_code}")
        except requests.exceptions.RequestException:
            print("Error: Could not connect to the website.")


if __name__ == "__main__":
    main()
