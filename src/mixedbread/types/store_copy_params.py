# File generated from our OpenAPI spec by sdkgen. See CONTRIBUTING.md for details.

from __future__ import annotations

from typing import Optional
from typing_extensions import Required, TypedDict

from .._types import SequenceNotStr

__all__ = ["StoreCopyParams"]


class StoreCopyParams(TypedDict, total=False):
    name: Required[str]
    """Name of the new store.

    Can only contain lowercase letters, numbers, periods (.), and hyphens (-).
    """

    description: Optional[str]
    """Description of the new store; the source's when omitted"""

    metadata: object
    """Metadata of the new store; the source's when omitted"""

    tags: Optional[SequenceNotStr[str]]
    """Tags of the new store; the source's when omitted"""
