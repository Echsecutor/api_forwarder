"""API Forwarder - CORS forwarding proxy service."""
import sys
from pathlib import Path
from typing import Optional

import httpx
import uvicorn
from fastapi import FastAPI, Request, Response

from config import Config


# Configuration will be loaded at startup
config: Optional[Config] = None

# Create FastAPI app
app = FastAPI(
    title="API Forwarder",
    description="CORS forwarding proxy service",
    version="0.1.0",
)


@app.on_event("startup")
async def startup_event():
    """Load configuration on startup."""
    global config
    try:
        config = Config.from_yaml("config.yaml")
        print(f"Configuration loaded: forwarding to {config.target_domain}")
    except Exception as e:
        print(f"Error loading configuration: {e}", file=sys.stderr)
        sys.exit(1)


def filter_headers(headers: httpx.Headers, whitelist: list[str]) -> dict[str, str]:
    """Filter headers based on whitelist (case-insensitive)."""
    filtered = {}
    for key, value in headers.items():
        if key.lower() in whitelist:
            filtered[key] = value
    return filtered


@app.api_route("/{path:path}", methods=["GET", "POST", "PUT", "DELETE", "PATCH", "HEAD", "OPTIONS"])
async def forward_request(request: Request, path: str):
    """
    Forward incoming request to target domain.
    
    - Preserves HTTP method, path, query string, and body
    - Filters request headers based on whitelist
    - Forwards to configured target domain
    - Filters response headers based on whitelist
    - Returns response to client
    """
    if config is None:
        return Response(
            content="Service not ready: configuration not loaded",
            status_code=503,
            headers={"Content-Type": "text/plain"},
        )
    # Build target URL
    target_url = f"{config.target_domain}/{path}"
    if request.url.query:
        target_url += f"?{request.url.query}"
    
    # Filter request headers
    filtered_request_headers = filter_headers(request.headers, config.request_headers_whitelist)
    
    # Read request body
    body = await request.body()
    
    # Create HTTP client
    async with httpx.AsyncClient(follow_redirects=False, timeout=30.0) as client:
        try:
            # Forward request to target
            response = await client.request(
                method=request.method,
                url=target_url,
                headers=filtered_request_headers,
                content=body if body else None,
            )
            
            # Filter response headers
            filtered_response_headers = filter_headers(
                response.headers,
                config.response_headers_whitelist
            )
            
            # Add CORS headers to allow cross-origin requests
            filtered_response_headers["Access-Control-Allow-Origin"] = "*"
            filtered_response_headers["Access-Control-Allow-Methods"] = "GET, POST, PUT, DELETE, PATCH, HEAD, OPTIONS"
            filtered_response_headers["Access-Control-Allow-Headers"] = "*"
            filtered_response_headers["Access-Control-Expose-Headers"] = "*"
            
            # Return response
            return Response(
                content=response.content,
                status_code=response.status_code,
                headers=filtered_response_headers,
            )
            
        except httpx.RequestError as e:
            return Response(
                content=f"Error forwarding request: {str(e)}",
                status_code=502,
                headers={
                    "Content-Type": "text/plain",
                    "Access-Control-Allow-Origin": "*",
                },
            )


@app.get("/health")
async def health_check():
    """Health check endpoint."""
    if config is None:
        return {
            "status": "not_ready",
            "error": "Configuration not loaded",
        }
    return {
        "status": "healthy",
        "target_domain": config.target_domain,
        "listen_port": config.listen_port,
    }


def main():
    """Run the API forwarder service."""
    # Load config to get the port number
    try:
        temp_config = Config.from_yaml("config.yaml")
    except Exception as e:
        print(f"Error loading configuration: {e}", file=sys.stderr)
        sys.exit(1)
    
    print(f"Starting API Forwarder on port {temp_config.listen_port}")
    print(f"Forwarding to: {temp_config.target_domain}")
    print(f"Request headers whitelist: {', '.join(temp_config.request_headers_whitelist)}")
    print(f"Response headers whitelist: {', '.join(temp_config.response_headers_whitelist)}")
    
    uvicorn.run(
        "main:app",
        host="0.0.0.0",
        port=temp_config.listen_port,
        log_level="info",
    )


if __name__ == "__main__":
    main()
