# File generated from our OpenAPI spec by sdkgen. See CONTRIBUTING.md for details.

from __future__ import annotations

from typing import Union, Optional
from typing_extensions import TypeAlias, TypedDict

from .rerank_config_param import RerankConfigParam
from .search_distinct_param import SearchDistinctParam
from .agentic_search_config_param import AgenticSearchConfigParam

__all__ = ["StoreChunkSearchOptionsParam", "Rerank", "Agentic"]

Rerank: TypeAlias = Union[bool, RerankConfigParam]

Agentic: TypeAlias = Union[bool, AgenticSearchConfigParam]


class StoreChunkSearchOptionsParam(TypedDict, total=False):
    """Options for configuring store chunk searches."""

    score_threshold: float
    """Minimum similarity score threshold"""

    rewrite_query: bool
    """Whether to rewrite the query.

    Ignored when agentic is enabled (the agent handles query decomposition).
    """

    rerank: Optional[Rerank]
    """Whether to rerank results and optional reranking configuration.

    Ignored when agentic is enabled (the agent handles ranking).
    """

    agentic: Optional[Agentic]
    """
    Whether to use agentic multi-query search with automatic query decomposition and
    ranking. When enabled, rewrite_query and rerank options are ignored.
    """

    return_metadata: bool
    """Whether to return file metadata"""

    distinct: Optional[SearchDistinctParam]
    """Keep at most `per_value` results per value of a field."""

    candidates_per_store: Optional[int]
    """Number of chunks each store contributes to the results.

    By default the search keeps the best `top_k` chunks across all stores, which one
    large store can fill on its own. When set, each store is searched on its own and
    its best `candidates_per_store` chunks are pooled. The search returns the best
    `top_k` of the pool, ordered by the reranker when `rerank` is set and by score
    otherwise, and fewer than `top_k` when the pool is smaller. Not supported with
    agentic search or the web store.
    """
