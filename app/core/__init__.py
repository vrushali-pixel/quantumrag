"""Cross-cutting infrastructure: configuration, logging and request IDs.

Everything else imports from here, and this package imports from nothing else in
``app``. Keeping it at the bottom of the dependency graph avoids import cycles and
gives one place where settings are read from the environment.

Filled in: R0-S3.
"""
