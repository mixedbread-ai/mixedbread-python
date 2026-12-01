# File generated from our OpenAPI spec by sdkgen. See CONTRIBUTING.md for details.

from __future__ import annotations

from typing import Union
from typing_extensions import TypeAlias, TypedDict

from .contextualization_config_param import ContextualizationConfigParam

__all__ = ["StoreConfigParam", "Contextualization"]

Contextualization: TypeAlias = Union[bool, ContextualizationConfigParam]


class StoreConfigParam(TypedDict, total=False):
    """Configuration for a store."""

    contextualization: Contextualization
    """Include additional context when embedding chunks."""

    keep_chunk_files: bool
    """
    Whether to store a file for each chunk with media content, such as a PDF page
    image or an audio clip. When false, a chunk's content is generated from its
    source file when it is requested: the store uses far less storage, and fetching
    a chunk's content takes longer the first time. Applies to files ingested from
    then on; chunk content already stored stays available.
    """
