# File generated from our OpenAPI spec by sdkgen. See CONTRIBUTING.md for details.

from typing import List, Optional
from typing_extensions import Literal

from ..._models import BaseModel
from .store_file import StoreFile

__all__ = ["FileListResponse", "Pagination"]


class Pagination(BaseModel):
    """The pagination part of a list response."""

    has_more: bool
    """
    Contextual direction-aware flag: True if more items exist in the requested
    pagination direction. For 'after': more items after this page. For 'before':
    more items before this page.
    """

    first_cursor: Optional[str] = None
    """Cursor of the first item in this page.

    Use for backward pagination. None if page is empty.
    """

    last_cursor: Optional[str] = None
    """Cursor of the last item in this page.

    Use for forward pagination. None if page is empty.
    """

    total: Optional[int] = None
    """Total number of items available across all pages.

    Only included when include_total=true was requested. Expensive operation - use
    sparingly.
    """


class FileListResponse(BaseModel):
    """A page of store files."""

    pagination: Pagination
    """The pagination part of a list response."""

    object: Literal["list"]
    """The object type of the response"""

    data: List[StoreFile]
    """The list of store files"""
