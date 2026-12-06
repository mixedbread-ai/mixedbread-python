# File generated from our OpenAPI spec by sdkgen. See CONTRIBUTING.md for details.

from __future__ import annotations

from typing import Optional
from typing_extensions import TypedDict

from .._types import SequenceNotStr
from .expires_after_param import ExpiresAfterParam

__all__ = ["StoreUpdateParams"]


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
    """The license under which the store's content may be used"""

    expires_after: Optional[ExpiresAfterParam]
    """Represents an expiration policy for a store."""

    metadata: object
    """Optional metadata key-value pairs"""

    tags: Optional[SequenceNotStr[str]]
    """Replaces the store's tags when set.

    Each tag is trimmed, lowercased and deduplicated.
    """
