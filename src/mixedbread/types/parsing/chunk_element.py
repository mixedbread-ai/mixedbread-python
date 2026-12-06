# File generated from our OpenAPI spec by sdkgen. See CONTRIBUTING.md for details.

from typing import List, Optional
from typing_extensions import Literal

from ..._models import BaseModel
from .element_type import ElementType

__all__ = ["ChunkElement"]


class ChunkElement(BaseModel):
    """An element extracted from a document with its content and metadata."""

    type: ElementType
    """The type of the extracted element"""

    confidence: float
    """The confidence score of the extraction"""

    bbox: List[float]
    """The bounding box coordinates [x1, y1, x2, y2]"""

    page: int
    """The page number where the element was found"""

    content: str
    """The extracted text content of the element"""

    summary: Optional[str] = None
    """A brief summary of the element's content"""

    image: Optional[str] = None
    """The base64-encoded image data for figure elements"""

    category: Optional[
        Literal[
            "header",
            "footer",
            "title",
            "section-header",
            "page-number",
            "figure",
            "table",
            "form",
            "text",
            "footnote",
            "caption",
            "chart",
            "formula",
            "code",
            "table-of-contents",
            "bibliography",
            "signature",
        ]
    ] = None
    """Finer layout category of the region (e.g.

    caption, chart, formula); null for results parsed before categories existed
    """

    heading_level: Optional[int] = None
    """Section heading level, 1 = top level; set on section-header elements"""
