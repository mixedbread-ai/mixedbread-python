# File generated from our OpenAPI spec by sdkgen. See CONTRIBUTING.md for details.

from .._models import BaseModel

__all__ = ["FileCounts"]


class FileCounts(BaseModel):
    """Tracks counts of files in different states within a store."""

    pending: int
    """Number of files waiting to be processed"""

    in_progress: int
    """Number of files currently being processed"""

    cancelled: int
    """Number of files whose processing was cancelled"""

    completed: int
    """Number of successfully processed files"""

    failed: int
    """Number of files that failed processing"""

    total: int
    """Total number of files"""
