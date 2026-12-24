import requests
from urllib.parse import urljoin
def get_actual_url(url):

    if url.startswith("/"):
        url = urljoin("https://duckduckgo.com", url)

    try:
        response = requests.get(
            url,
            allow_redirects=True,
            timeout=10,
            headers={"User-Agent": "Mozilla/5.0"}
        )

        return response.url

    except requests.RequestException:
        return url