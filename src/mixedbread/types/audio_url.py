# File generated from our OpenAPI spec by sdkgen. See CONTRIBUTING.md for details.

from .._models import BaseModel

__all__ = ["AudioURL"]


class AudioURL(BaseModel):
    url: str
    """The audio URL. Can be either a URL or a Data URI."""
