# File generated from our OpenAPI spec by sdkgen. See CONTRIBUTING.md for details.

from __future__ import annotations

from typing import Optional
from typing_extensions import TypedDict

from .._types import SequenceNotStr
from .expires_after_param import ExpiresAfterParam

__all__ = ["StoreUpdateParams", "Config"]


class Config(TypedDict, total=False):
    """
    The store config fields an update may change: those that only decide what is
    stored from now on.
    """

    keep_chunk_files: Optional[bool]
    """
    Whether to store a file for each chunk with media content, such as a PDF page
    image or an audio clip. When false, a chunk's content is generated from its
    source file when it is requested: the store uses far less storage, and fetching
    a chunk's content takes longer the first time. Applies to files ingested from
    then on; chunk content already stored stays available.
    """


class StoreUpdateParams(TypedDict, total=False):
    name: Optional[str]
    """New name for the store.

    Can only contain lowercase letters, numbers, periods (.), and hyphens (-).
    """

    description: Optional[str]
    """New description"""

    is_public: Optional[bool]
    """Whether the store can be accessed by anyone with valid login credentials"""

    license: Optional[str]
    """License for public stores"""

    expires_after: Optional[ExpiresAfterParam]
    """Represents an expiration policy for a store."""

    metadata: object
    """Optional metadata key-value pairs"""

    tags: Optional[SequenceNotStr[str]]
    """New tags for the store, replacing the current ones. Send an empty list to clear."""

    config: Optional[Config]
    """
    The store config fields an update may change: those that only decide what is
    stored from now on.
    """
