# API Forwarder

A lightweight CORS forwarding proxy service that accepts HTTP requests and forwards them to a configured target domain. Perfect for bypassing restrictive CORS policies during development or when integrating with third-party APIs that don't properly support cross-origin requests.

## Overview

The service acts as a transparent proxy between your client application and a target API. It forwards requests with configurable header filtering, adds proper CORS headers to responses, and relays everything back to the client.

**Project Structure:**
- `src/` - Main application code (FastAPI-based service)
- `config.yaml` - Configuration file (target domain, ports, header whitelists)
- `requirements.txt` - Python dependencies
- `Dockerfile` - Container deployment configuration
- `run.sh` - Local development startup script
- `test/` - Test scripts and configurations
- `.cursor/notes/` - AI agent notes and architecture documentation
- `CHANGELOG.md` - Version history following Keep a Changelog format

## Quick Start

Get API Forwarder running in under 5 minutes.

### Step 1: Configure Target Domain

Edit `config.yaml`:

```yaml
target_domain: "https://httpbin.org"  # Change to your API
listen_port: 8080
```

### Step 2: Start the Service

**Option A: Using the run script (recommended)**

```bash
./run.sh
```

**Option B: Manual setup**

```bash
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
cd src && python main.py
```

**Option C: Using Docker**

```bash
docker build -t api-forwarder .
docker run -p 8080:8080 api-forwarder
```

### Step 3: Test the Service

```bash
# Check health
curl http://localhost:8080/health

# Make a test request (if using httpbin.org as target)
curl http://localhost:8080/get
```

### Step 4: Use in Your Application

Instead of calling:
```javascript
// This fails due to CORS
fetch('https://api.example.com/endpoint')
```

Call through the proxy:
```javascript
// This works!
fetch('http://localhost:8080/endpoint')
```

## Usage

### Configuration

Edit `config.yaml` to set your target domain and customize settings:

```yaml
target_domain: "https://api.example.com"
listen_port: 8080
request_headers_whitelist:
  - authorization
  - x-api-key
  - content-type
  # ... more headers
response_headers_whitelist:
  - content-type
  - set-cookie
  # ... more headers
```

### Configuration Tips

- **Request headers whitelist**: Add any custom API key headers your target API needs
- **Response headers whitelist**: Add any headers you need to read in your client
- **Port**: Change `listen_port` if 8080 is already in use

### Making Requests

Once running, forward requests through the proxy:

```bash
# Original API endpoint: https://api.example.com/users
# Proxied endpoint: http://localhost:8080/users

curl http://localhost:8080/users
```

The proxy will:
1. Forward your request to `https://api.example.com/users`
2. Strip non-whitelisted request headers
3. Receive the response
4. Strip non-whitelisted response headers
5. Add CORS headers (`Access-Control-Allow-Origin: *`, etc.)
6. Return the response to your client

## Features

- Transparent HTTP method forwarding (GET, POST, PUT, DELETE, PATCH, HEAD, OPTIONS)
- Path and query string preservation
- Request/response body forwarding
- Configurable header filtering (whitelist-based)
- Automatic CORS header injection
- Async request handling with httpx and FastAPI
- Docker-ready deployment

## Testing

Run the integration test to verify the service works:

```bash
# Make sure service is running first
./run.sh

# In another terminal, run the test
python test/test_service.py
```
