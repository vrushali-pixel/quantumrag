"""Ingestion pipeline: parse documents, chunk them and store chunks with embeddings.

Ingestion is the write path and retrieval is the read path. They change for
different reasons and run in different processes (worker vs request), so they
live apart.

Filled in: R1.
"""
