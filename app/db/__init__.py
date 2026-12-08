"""Persistence: ORM models and database session management.

Isolating storage behind this package keeps SQL and session lifetimes out of
routes and pipelines, and makes schema changes (Alembic migrations) a reviewable
unit of their own.

Filled in: R0-S4.
"""
