# File generated from our OpenAPI spec by sdkgen. See CONTRIBUTING.md for details.

from .._models import BaseModel

__all__ = ["VideoURL"]


class VideoURL(BaseModel):
    url: str
    """The video URL. Can be either a URL or a Data URI."""
