# File generated from our OpenAPI spec by sdkgen. See CONTRIBUTING.md for details.

from typing import Union, Optional
from typing_extensions import TypeAlias

from .._models import BaseModel
from .contextualization_config import ContextualizationConfig

__all__ = ["StoreConfig", "Contextualization"]

Contextualization: TypeAlias = Union[bool, ContextualizationConfig]


class StoreConfig(BaseModel):
    """Configuration for a store."""

    contextualization: Optional[Contextualization] = None
    """Include additional context when embedding chunks."""

    keep_chunk_files: Optional[bool] = None
    """
    Whether to store a file for each chunk with media content, such as a PDF page
    image or an audio clip. When false, a chunk's content is generated from its
    source file when it is requested: the store uses far less storage, and fetching
    a chunk's content takes longer the first time. Applies to files ingested from
    then on; chunk content already stored stays available.
    """
