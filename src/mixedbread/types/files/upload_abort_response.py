# File generated from our OpenAPI spec by sdkgen. See CONTRIBUTING.md for details.

from typing import Optional
from typing_extensions import Literal

from ..._models import BaseModel

__all__ = ["UploadAbortResponse"]


class UploadAbortResponse(BaseModel):
    """A deleted file (or an aborted upload)."""

    id: str
    """The ID of the deleted file"""

    deleted: Optional[bool] = None
    """Whether the file was deleted"""

    object: Literal["file"]
    """The type of the deleted object"""
