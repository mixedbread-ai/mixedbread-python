# File generated from our OpenAPI spec by sdkgen. See CONTRIBUTING.md for details.

from __future__ import annotations

from typing import Optional
from typing_extensions import Required, TypedDict

from .._types import SequenceNotStr
from .store_config_param import StoreConfigParam
from .expires_after_param import ExpiresAfterParam

__all__ = ["StoreCreateParams"]


class StoreCreateParams(TypedDict, total=False):
    name: Required[str]
    """Name for the new store.

    Can only contain lowercase letters, numbers, periods (.), and hyphens (-).
    """

    description: Optional[str]
    """Description of the store"""

    is_public: bool
    """Whether the store can be accessed by anyone with valid login credentials"""

    license: Optional[str]
    """The license under which the store's content may be used"""

    expires_after: Optional[ExpiresAfterParam]
    """Represents an expiration policy for a store."""

    metadata: object
    """Optional metadata key-value pairs"""

    tags: SequenceNotStr[str]
    """Tags to organize the store and scope access to it.

    Each tag is trimmed, lowercased and deduplicated.
    """

    config: Optional[StoreConfigParam]
    """Configuration for a store."""

    file_ids: Optional[SequenceNotStr[str]]
    """Optional list of file IDs"""
