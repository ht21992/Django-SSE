# Django Server-Sent Events (SSE) – Simple Example

This document describes a minimal Server-Sent Events (SSE) implementation using Django.
SSE allows the server to push real-time updates to the browser over a single HTTP connection.

---

## What is SSE?

Server-Sent Events is a browser technology that:
- Uses standard HTTP
- Keeps one long-lived connection
- Streams text updates from server → client
- Is supported natively via EventSource

Best use cases:
- Live notifications
- Progress updates
- Logs / status streams
- Dashboards

---

## Requirements

- Python 3.9+
- Django 4+
- Modern browser (Chrome, Firefox, Safari)

No third-party packages required.


