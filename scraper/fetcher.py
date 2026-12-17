
import time
import requests


class PageFetcher:
    def __init__(self, delay=1, max_retries=3):
        self.delay = delay
        self.max_retries = max_retries
        self.last_request_time = 0

        self.session = requests.Session()

        self.session.headers.update({
            "User-Agent": "Mozilla/5.0 (compatible; BookScraper/1.0)"
        })

    def fetch(self, url):
        for attempt in range(self.max_retries):
            # Rate limiting
            elapsed = time.monotonic() - self.last_request_time
            if elapsed < self.delay:
                time.sleep(self.delay - elapsed)

            try:
                self.last_request_time = time.monotonic()

                response = self.session.get(
                    url,
                    timeout=15
                )

                # Retry temporary server errors
                if response.status_code in (429, 500, 502, 503, 504):
                    if attempt < self.max_retries - 1:
                        time.sleep(2 ** attempt)
                        continue

                response.raise_for_status()
                return response.text

            except requests.RequestException:
                if attempt == self.max_retries - 1:
                    raise

                time.sleep(2 ** attempt)

        raise RuntimeError("Unable to fetch the webpage.")
