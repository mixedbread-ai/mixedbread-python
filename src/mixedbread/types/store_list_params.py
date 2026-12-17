# File generated from our OpenAPI spec by sdkgen. See CONTRIBUTING.md for details.

from __future__ import annotations

from typing import Optional
from typing_extensions import TypedDict

from .._types import SequenceNotStr

__all__ = ["StoreListParams"]


class StoreListParams(TypedDict, total=False):
    limit: int
    """Maximum number of items to return per page (1-100)"""

    after: Optional[str]
    """Cursor for forward pagination - get items after this position.

    Use last_cursor from previous response.
    """

    before: Optional[str]
    """Cursor for backward pagination - get items before this position.

    Use first_cursor from previous response.
    """

    include_total: bool
    """Whether to include total count in response (expensive operation)"""

    q: Optional[str]
    """Search query for fuzzy matching over name and description fields"""

    tags: Optional[SequenceNotStr[str]]
    """Only return stores that carry every one of these tags"""

    managed: Optional[bool]
    """
    `true` returns only stores an integration manages, `false` only the others:
    stores you create and stores several integration connections feed
    """
