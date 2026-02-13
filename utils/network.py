"""Network utility functions"""
import socket
import requests

def check_port_open(host, port, timeout=3):
    """Check if a port is open"""
    sock = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    sock.settimeout(timeout)
    try:
        result = sock.connect_ex((host, port))
        sock.close()
        return result == 0
    except:
        return False

def get_http_headers(host, port, timeout=5, ssl=False):
    """Get HTTP headers from a host"""
    protocol = "https" if ssl else "http"
    url = f"{protocol}://{host}:{port}/"
    try:
        resp = requests.get(url, timeout=timeout, verify=False, allow_redirects=True)
        return dict(resp.headers)
    except:
        return {}

def resolve_hostname(hostname):
    """Resolve hostname to IP"""
    try:
        return socket.gethostbyname(hostname)
    except:
        return None
