# File generated from our OpenAPI spec by sdkgen. See CONTRIBUTING.md for details.

from typing import List, Optional
from typing_extensions import Literal

from .._models import BaseModel
from .shared.usage import Usage

__all__ = ["RerankResponse", "Data"]


class Data(BaseModel):
    """The ranked documents."""

    index: int
    """The index of the document."""

    score: float
    """Relevance on a 0-1 scale."""

    input: Optional[object] = None
    """The input document."""

    object: Literal["rank_result"]
    """The object type."""


class RerankResponse(BaseModel):
    """The reranked documents of a request."""

    usage: Usage
    """The usage of the model"""

    model: str
    """The model used"""

    data: List[Data]
    """The ranked documents."""

    object: Literal["list"]
    """The object type of the response"""

    top_k: int
    """The number of documents to return."""

    return_input: bool
    """Whether to return the documents."""
