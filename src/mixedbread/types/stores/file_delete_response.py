# File generated from our OpenAPI spec by sdkgen. See CONTRIBUTING.md for details.

from typing_extensions import Literal

from ..._models import BaseModel

__all__ = ["FileDeleteResponse"]


class FileDeleteResponse(BaseModel):
    """Response model for file deletion."""

    id: str
    """ID of the deleted file"""

    deleted: bool
    """Whether the deletion was successful"""

    object: Literal["store.file"]
    """Type of the deleted object"""
