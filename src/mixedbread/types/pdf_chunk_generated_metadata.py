# File generated from our OpenAPI spec by sdkgen. See CONTRIBUTING.md for details.

from typing import TYPE_CHECKING, Dict, List, Optional
from typing_extensions import Literal

from pydantic import Field as FieldInfo

from .._models import BaseModel

__all__ = ["PdfChunkGeneratedMetadata", "Layout", "LayoutElement"]


class LayoutElement(BaseModel):
    """A single detected layout element and its location on the page image."""

    bbox: List[float]
    """`[x1, y1, x2, y2]` in page-image pixel space."""

    type: str
    """The element type, e.g. "table", "figure", "text"."""

    text: Optional[str] = None

    category: Optional[str] = None
    """The layout detector's finer category (e.g.

    "caption", "chart"); unset on pages parsed before it existed, and then left out
    so the stored shape is kept.
    """

    heading_level: Optional[int] = None
    """
    A section header's level below the title; unset on pages parsed before it
    existed.
    """


class Layout(BaseModel):
    """Populated in high-quality mode (also covers slides/word, which parse via PDF)."""

    width: Optional[int] = None

    height: Optional[int] = None

    elements: Optional[List[LayoutElement]] = None


class PdfChunkGeneratedMetadata(BaseModel):
    type: Optional[Literal["pdf"]] = None

    file_type: Optional[Literal["application/pdf"]] = None

    total_pages: Optional[int] = None

    total_size: Optional[int] = None

    file_extension: Optional[str] = None

    layout: Optional[Layout] = None
    """Populated in high-quality mode (also covers slides/word, which parse via PDF)."""

    if TYPE_CHECKING:
        # Some versions of Pydantic <2.8.0 have a bug and don’t allow assigning a
        # value to this field, so for compatibility we avoid doing it at runtime.
        __pydantic_extra__: Dict[str, object] = FieldInfo(init=False)  # pyright: ignore[reportIncompatibleVariableOverride]

        # Stub to indicate that arbitrary properties are accepted.
        # To access properties that are not valid identifiers you can use `getattr`, e.g.
        # `getattr(obj, '$type')`
        def __getattr__(self, attr: str) -> object: ...
    else:
        __pydantic_extra__: Dict[str, object]
