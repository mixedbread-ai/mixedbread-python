# File generated from our OpenAPI spec by sdkgen. See CONTRIBUTING.md for details.

from __future__ import annotations

from typing import Union, Optional
from typing_extensions import Literal, Required, TypeAlias, TypedDict

from .oauth2_params import Oauth2Params
from .api_key_create_or_update_params import APIKeyCreateOrUpdateParams

__all__ = ["DataSourceUpdateParams", "NotionDataSource", "NotionDataSourceAuthParams", "LinearDataSource"]


class NotionDataSource(TypedDict, total=False):
    """Parameters for creating or updating a Notion data source."""

    type: Literal["notion"]
    """The type of data source to create"""

    name: Required[str]
    """The name of the data source"""

    metadata: object
    """The metadata of the data source"""

    auth_params: Optional[NotionDataSourceAuthParams]
    """The authentication parameters of the data source.

    Notion supports OAuth2 and API key.
    """


NotionDataSourceAuthParams: TypeAlias = Union[Oauth2Params, APIKeyCreateOrUpdateParams]


class LinearDataSource(TypedDict, total=False):
    """Parameters for creating or updating a Linear data source."""

    type: Literal["linear"]
    """The type of data source to create"""

    name: Required[str]
    """The name of the data source"""

    metadata: object
    """The metadata of the data source"""

    auth_params: Optional[Oauth2Params]
    """The authentication parameters of the data source. Linear only supports OAuth2."""


DataSourceUpdateParams: TypeAlias = Union[NotionDataSource, LinearDataSource]
