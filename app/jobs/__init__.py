"""Background work: the Celery app and its tasks.

Slow work (parsing, embedding) runs outside the request cycle. Tasks are thin
wrappers that call the domain packages, so the same logic runs whether it is
triggered by a worker, a test or a script.

Filled in: R0-S5.
"""
