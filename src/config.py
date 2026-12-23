import yaml
import os

CONFIG_PATH = os.path.join(os.path.dirname(__file__), "config.yaml")

def load_config():
    """Load configuration from YAML file."""
    with open(CONFIG_PATH, "r") as f:
        cfg = yaml.safe_load(f)
    return cfg

def get_proxies(config):
    """Return a list of proxies to use for attacks."""
    url = config["proxies"]["source_url"]
    count = config["proxies"]["count"]
    # Use the new residential‑proxy fetcher
    from .proxy_handler import fetch_residential_proxies
    return fetch_residential_proxies(url, count)