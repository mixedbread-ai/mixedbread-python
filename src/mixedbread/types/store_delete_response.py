# File generated from our OpenAPI spec by sdkgen. See CONTRIBUTING.md for details.

from typing_extensions import Literal

from .._models import BaseModel

__all__ = ["StoreDeleteResponse"]


class StoreDeleteResponse(BaseModel):
    """Response model for store deletion."""

    id: str
    """ID of the deleted store"""

    deleted: bool
    """Whether the deletion was successful"""

    object: Literal["store"]
    """Type of the deleted object"""
