# Security Policy

## Scope & Architecture

**Fizland MCP** (`https://fizland.com/api/mcp`) is a public, read-only **Model Context Protocol** server and zero-dependency Python SDK (`pip install "git+https://github.com/fizland-com/fizland-mcp.git#subdirectory=sdk/python"`) providing structured US stock market and regulatory disclosure intelligence (SEC Form 13F, Form 4, Congressional STOCK Act, Federal Reserve rates, and earnings calendars).

- **Zero authentication required:** no user credentials, cookies, OAuth tokens, or private API keys are accepted or stored.
- **Read-only surface:** all 20 MCP tools and 28 resources are strictly read-only queries against verified public filings.
- **No dynamic code execution:** zero external runtime dependencies in the Python SDK (`urllib` standard library only).

## Supported Versions

| Version | Supported |
| --- | --- |
| `1.3.x` | Yes |
| `< 1.3.0` | Upgrade to latest |

## Reporting a Vulnerability

If you discover a security issue, data integrity concern, or unexpected response in `https://fizland.com/api/mcp`, `/.well-known/mcp.json`, or `fizland-com/fizland-mcp`:

1. Open a private security advisory via GitHub Security Advisories on `fizland-com/fizland-mcp`, or email `support@fizland.com`.
2. Please include the endpoint or tool name, reproduction payload (sanitized), and expected vs actual behavior.
3. We acknowledge reports within 48 hours and deploy fixes directly to the hosted MCP endpoint and SDK.
