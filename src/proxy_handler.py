import requests
from bs4 import BeautifulSoup

def fetch_residential_proxies(url, count):
    """
    Download a list of residential proxies from the given URL
    and return the first `count` entries.
    The function expects a table with columns:
      IP, Port, Code, Anonymity, Google, HTTPS, Last Checked, Last Updated
    and a column `Anonymity` with the value "Residential".
    """
    resp = requests.get(url)
    resp.raise_for_status()
    soup = BeautifulSoup(resp.text, "html.parser")
    table = soup.find("table", {"id": "proxylisttable"})
    proxies = []

    # Header row is first, skip it
    for row in table.find_all("tr")[1:]:
        cells = row.find_all("td")
        if len(cells) < 8:
            continue
        ip = cells[0].text.strip()
        port = int(cells[1].text.strip())
        anonymity = cells[4].text.strip()
        # Filter residential proxies only
        if anonymity.lower() == "residential":
            proxies.append(f"{ip}:{port}")
        if len(proxies) == count:
            break
    return proxies