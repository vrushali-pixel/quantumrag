"""HTTP layer: routes, request/response schemas and status codes. No business logic.

Routes only translate HTTP into calls on the domain packages and translate the
results back. Keeping logic out of this layer means it can be unit-tested without
a web server, and reused from a Celery task or CLI without going through HTTP.

Filled in: R0-S3.
"""
