# File generated from our OpenAPI spec by sdkgen. See CONTRIBUTING.md for details.

from typing import List, Optional
from typing_extensions import Literal

from ..._models import BaseModel
from .store_file_status import StoreFileStatus

__all__ = ["StoreFileBatch", "Data", "DataError"]


class DataError(BaseModel):
    """Why the item was not added"""

    code: str
    """Error code"""

    message: str
    """Error message"""


class Data(BaseModel):
    """Outcome of each item, in request order"""

    file_id: str
    """ID of the file the item named"""

    external_id: Optional[str] = None
    """External identifier the item named"""

    status: Optional[StoreFileStatus] = None
    """Status of the created store file"""

    error: Optional[DataError] = None
    """Why the item was not added"""


class StoreFileBatch(BaseModel):
    """The outcome of a file batch."""

    data: List[Data]
    """Outcome of each item, in request order"""

    object: Literal["store.file_batch"]
    """Type of the object"""
