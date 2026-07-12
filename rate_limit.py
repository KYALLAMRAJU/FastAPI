"""
rate_limit.py — Shared SlowAPI rate limiter instance.

Placed in its own module so it can be imported by both main.py (to attach to app
state and register SlowAPIMiddleware) and any router that needs @limiter.limit().

Gap #19 — Rate limiting on auth endpoints.
"""

from slowapi import Limiter
from slowapi.util import get_remote_address

# key_func=get_remote_address → rate-limit per client IP address.
# For production behind a reverse proxy (nginx/AWS ALB), set:
#   key_func=get_remote_address  and  set FORWARDED_ALLOW_IPS or trust X-Forwarded-For.
limiter = Limiter(key_func=get_remote_address)

