
from unittest.mock import Mock, patch

import requests

from scraper.fetcher import PageFetcher


def test_fetch_success():
    fetcher = PageFetcher(delay=0)

    mock_response = Mock()
    mock_response.status_code = 200
    mock_response.text = "<html>Test Page</html>"
    mock_response.raise_for_status.return_value = None

    with patch.object(
        fetcher.session,
        "get",
        return_value=mock_response
    ):
        result = fetcher.fetch("https://example.com")

    assert result == "<html>Test Page</html>"


def test_fetch_retries_after_server_error():
    fetcher = PageFetcher(delay=0, max_retries=2)

    mock_response = Mock()
    mock_response.status_code = 503

    success_response = Mock()
    success_response.status_code = 200
    success_response.text = "Success"
    success_response.raise_for_status.return_value = None

    with patch.object(
        fetcher.session,
        "get",
        side_effect=[mock_response, success_response]
    ), patch("scraper.fetcher.time.sleep"):
        result = fetcher.fetch("https://example.com")

    assert result == "Success"


def test_fetch_failure_after_retries():
    fetcher = PageFetcher(delay=0, max_retries=2)

    with patch.object(
        fetcher.session,
        "get",
        side_effect=requests.RequestException("Connection failed")
    ), patch("scraper.fetcher.time.sleep"):
        try:
            fetcher.fetch("https://example.com")
            assert False, "Expected RequestException"
        except requests.RequestException:
            pass
