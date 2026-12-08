"""Retrieval: find the top-k chunks for a question and rank them.

The read path, kept separate from ingestion so it can be evaluated and tuned
(hit rate@k) without touching how documents are stored.

Filled in: R1.
"""
