"""Configuration loader for API Forwarder."""
from pathlib import Path
from typing import List
import yaml


class Config:
    """Configuration for the API forwarder service."""

    def __init__(
        self,
        target_domain: str,
        listen_port: int = 8080,
        request_headers_whitelist: List[str] = None,
        response_headers_whitelist: List[str] = None,
    ):
        self.target_domain = target_domain.rstrip("/")
        self.listen_port = listen_port
        
        # Default request headers to forward
        self.request_headers_whitelist = request_headers_whitelist or [
            "authorization",
            "x-api-key",
            "x-auth-token",
            "api-key",
            "apikey",
            "cookie",
            "content-type",
            "content-length",
            "accept",
            "accept-encoding",
            "accept-language",
            "user-agent",
        ]
        
        # Default response headers to preserve
        self.response_headers_whitelist = response_headers_whitelist or [
            "content-type",
            "content-length",
            "set-cookie",
            "www-authenticate",
            "authorization",
            "cache-control",
            "expires",
            "last-modified",
            "etag",
            "location",
            "content-encoding",
            "transfer-encoding",
        ]
        
        # Normalize to lowercase for case-insensitive comparison
        self.request_headers_whitelist = [h.lower() for h in self.request_headers_whitelist]
        self.response_headers_whitelist = [h.lower() for h in self.response_headers_whitelist]

    @classmethod
    def from_yaml(cls, config_path: str = "config.yaml") -> "Config":
        """Load configuration from YAML file."""
        path = Path(config_path)
        
        if not path.exists():
            raise FileNotFoundError(f"Configuration file not found: {config_path}")
        
        with open(path, "r") as f:
            data = yaml.safe_load(f)
        
        if not data:
            raise ValueError("Configuration file is empty")
        
        if "target_domain" not in data:
            raise ValueError("target_domain is required in configuration")
        
        return cls(
            target_domain=data["target_domain"],
            listen_port=data.get("listen_port", 8080),
            request_headers_whitelist=data.get("request_headers_whitelist"),
            response_headers_whitelist=data.get("response_headers_whitelist"),
        )
