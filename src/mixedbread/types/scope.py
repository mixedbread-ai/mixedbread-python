# File generated from our OpenAPI spec by sdkgen. See CONTRIBUTING.md for details.

from typing import Optional
from typing_extensions import Literal

from .._models import BaseModel

__all__ = ["Scope"]


class Scope(BaseModel):
    """
    One entry of a scope: a method, optionally narrowed to a resource type, one
    resource, or (for stores) every store carrying a tag. A store entry with neither
    `resource_id` nor `tag` is org-wide.
    """

    method: Literal["read", "write", "delete", "list", "create", "search"]
    """What a scope entry allows."""

    resource_type: Optional[Literal["store", "completions"]] = None
    """What kind of resource a scope entry covers."""

    resource_id: Optional[str] = None
    """A store id or name."""

    tag: Optional[str] = None
    """
    A store scope with a tag covers every store carrying that tag; exclusive with
    `resource_id`.
    """
