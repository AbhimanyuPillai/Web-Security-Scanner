# test_project.py

from project import main
import pytest

def test_https_check_passes(capsys):
    """Test that a secure URL is correctly identified as PASSED."""
    main(["https://www.google.com"])
    captured = capsys.readouterr()
    assert "https_check: PASSED" in captured.out

def test_headers_check_fails(capsys):
    """Test that a website with missing headers fails."""
    main(["https://www.insecure-site.com"])
    captured = capsys.readouterr()
    assert "headers_check: FAILED" in captured.out

def test_vulnerable_path_found(capsys):
    """Test that a non-existent path is correctly identified."""
    main(["https://www.google.com/nonexistent"])
    captured = capsys.readouterr()
    assert "vulnerable_path_found: FAILED" in captured.out
