# File generated from our OpenAPI spec by sdkgen. See CONTRIBUTING.md for details.

from __future__ import annotations

from typing import Optional
from typing_extensions import Required, TypedDict

from .store_file_config_param import StoreFileConfigParam

__all__ = ["FileCreateParams"]


class FileCreateParams(TypedDict, total=False):
    metadata: object
    """Optional metadata for the file"""

    config: StoreFileConfigParam
    """Configuration for adding the file"""

    external_id: Optional[str]
    """External identifier for this file in the store"""

    overwrite: bool
    """If true, overwrite an existing file with the same external_id"""

    file_id: Required[str]
    """ID of the file to add"""

    experimental: Optional[StoreFileConfigParam]
    """Strategy for adding the file.

    This field is deprecated. Please use the top-level 'config' field instead. If
    this is provided, it will override the top-level 'config' field.
    """
