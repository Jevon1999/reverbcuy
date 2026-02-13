"""Payload encoding/decoding utilities"""
import base64
import urllib.parse

def encode_payload(payload, encoding="base64"):
    """Encode payload with specified encoding"""
    if isinstance(payload, str):
        payload = payload.encode("utf-8")
    
    if encoding == "base64":
        return base64.b64encode(payload).decode("ascii")
    elif encoding == "url":
        return urllib.parse.quote(payload, safe="")
    elif encoding == "hex":
        return payload.hex()
    else:
        raise ValueError(f"Unknown encoding: {encoding}")

def decode_payload(payload, encoding="base64"):
    """Decode payload with specified encoding"""
    if encoding == "base64":
        return base64.b64decode(payload)
    elif encoding == "url":
        return urllib.parse.unquote(payload).encode("utf-8")
    elif encoding == "hex":
        return bytes.fromhex(payload)
    else:
        raise ValueError(f"Unknown encoding: {encoding}")
