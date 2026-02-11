# Changelog

All notable changes to this project will be documented in this file.

The format is based on [Keep a Changelog](https://keepachangelog.com/en/1.1.0/),
and this project adheres to [Semantic Versioning](https://semver.org/spec/v2.0.0.html).

## [Unreleased]

### Added
- Initial project setup with FastAPI-based CORS forwarding proxy
- Configuration via YAML file (`config.yaml`)
  - Configurable target domain
  - Configurable listen port (default 8080)
  - Request header whitelist with sensible defaults
  - Response header whitelist with sensible defaults
- HTTP request forwarding with method, path, query string, and body preservation
- Header filtering for both requests and responses
- Python dependencies: FastAPI, httpx, uvicorn, pyyaml
- Example configuration file
- Docker support
- Quick start guide integrated into README
- Test scripts in `test/` directory

### Changed
- Merged QUICKSTART.md into README.md for consolidated documentation
- Moved test files to `test/` directory for better organization

### Removed
- Removed troubleshooting section from README (keep documentation concise)
- Removed example_usage.sh script (test_service.py provides sufficient testing)
