# File generated from our OpenAPI spec by sdkgen. See CONTRIBUTING.md for details.

from __future__ import annotations

from typing import Optional
from typing_extensions import Literal, Required, TypedDict

__all__ = ["ScopeParam"]


class ScopeParam(TypedDict, total=False):
    """
    One entry of a scope: a method, optionally narrowed to a resource type, one
    resource, or (for stores) every store carrying a tag. A store entry with neither
    `resource_id` nor `tag` is org-wide.
    """

    method: Required[Literal["read", "write", "delete", "list", "create", "search"]]
    """What a scope entry allows."""

    resource_type: Optional[Literal["store", "completions"]]
    """What kind of resource a scope entry covers."""

    resource_id: Optional[str]
    """A store id or name."""

    tag: Optional[str]
    """
    A store scope with a tag covers every store carrying that tag; exclusive with
    `resource_id`.
    """
