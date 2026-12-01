# File generated from our OpenAPI spec by sdkgen. See CONTRIBUTING.md for details.

from __future__ import annotations

import os
from typing import Any, cast

import pytest

from mixedbread import Mixedbread, AsyncMixedbread
from tests.utils import assert_matches_type
from mixedbread.types import (
    Store,
    StoreGrepResponse,
    StoreDecideResponse,
    StoreDeleteResponse,
    StoreSearchResponse,
    StoreListChunksResponse,
    StoreMetadataFacetsResponse,
    StoreQuestionAnsweringResponse,
)
from mixedbread.pagination import SyncCursor, AsyncCursor

base_url = os.environ.get("TEST_API_BASE_URL", "http://127.0.0.1:4010")


class TestStores:
    parametrize = pytest.mark.parametrize("client", [False, True], indirect=True, ids=["loose", "strict"])

    @parametrize
    def test_method_create(self, client: Mixedbread) -> None:
        store = client.stores.create(
            name="technical-documentation",
        )
        assert_matches_type(Store, store, path=["response"])

    @parametrize
    def test_method_create_with_all_params(self, client: Mixedbread) -> None:
        store = client.stores.create(
            name="technical-documentation",
            description="Contains technical specifications and guides",
            is_public=False,
            license="license",
            expires_after={
                "anchor": "last_active_at",
                "days": 0,
            },
            metadata={},
            tags=["production", "docs"],
            config={
                "contextualization": True,
                "keep_chunk_files": True,
            },
            file_ids=["182bd5e5-6e1a-4fe4-a799-aa6d9a6ab26e"],
        )
        assert_matches_type(Store, store, path=["response"])

    @parametrize
    def test_raw_response_create(self, client: Mixedbread) -> None:
        response = client.stores.with_raw_response.create(
            name="technical-documentation",
        )

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        store = response.parse()
        assert_matches_type(Store, store, path=["response"])

    @parametrize
    def test_streaming_response_create(self, client: Mixedbread) -> None:
        with client.stores.with_streaming_response.create(
            name="technical-documentation",
        ) as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            store = response.parse()
            assert_matches_type(Store, store, path=["response"])

        assert cast(Any, response.is_closed) is True

    @parametrize
    def test_method_retrieve(self, client: Mixedbread) -> None:
        store = client.stores.retrieve(
            "store_identifier",
        )
        assert_matches_type(Store, store, path=["response"])

    @parametrize
    def test_raw_response_retrieve(self, client: Mixedbread) -> None:
        response = client.stores.with_raw_response.retrieve(
            "store_identifier",
        )

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        store = response.parse()
        assert_matches_type(Store, store, path=["response"])

    @parametrize
    def test_streaming_response_retrieve(self, client: Mixedbread) -> None:
        with client.stores.with_streaming_response.retrieve(
            "store_identifier",
        ) as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            store = response.parse()
            assert_matches_type(Store, store, path=["response"])

        assert cast(Any, response.is_closed) is True

    @parametrize
    def test_path_params_retrieve(self, client: Mixedbread) -> None:
        with pytest.raises(ValueError, match=r"Expected a non-empty value for `store_identifier` but received ''"):
            client.stores.with_raw_response.retrieve(
                "",
            )

    @parametrize
    def test_method_update(self, client: Mixedbread) -> None:
        store = client.stores.update(
            store_identifier="store_identifier",
        )
        assert_matches_type(Store, store, path=["response"])

    @parametrize
    def test_method_update_with_all_params(self, client: Mixedbread) -> None:
        store = client.stores.update(
            store_identifier="store_identifier",
            name="x",
            description="description",
            is_public=True,
            license="license",
            expires_after={
                "anchor": "last_active_at",
                "days": 0,
            },
            metadata={},
            tags=["string"],
            config={"keep_chunk_files": True},
        )
        assert_matches_type(Store, store, path=["response"])

    @parametrize
    def test_raw_response_update(self, client: Mixedbread) -> None:
        response = client.stores.with_raw_response.update(
            store_identifier="store_identifier",
        )

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        store = response.parse()
        assert_matches_type(Store, store, path=["response"])

    @parametrize
    def test_streaming_response_update(self, client: Mixedbread) -> None:
        with client.stores.with_streaming_response.update(
            store_identifier="store_identifier",
        ) as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            store = response.parse()
            assert_matches_type(Store, store, path=["response"])

        assert cast(Any, response.is_closed) is True

    @parametrize
    def test_path_params_update(self, client: Mixedbread) -> None:
        with pytest.raises(ValueError, match=r"Expected a non-empty value for `store_identifier` but received ''"):
            client.stores.with_raw_response.update(
                store_identifier="",
            )

    @parametrize
    def test_method_list(self, client: Mixedbread) -> None:
        store = client.stores.list()
        assert_matches_type(SyncCursor[Store], store, path=["response"])

    @parametrize
    def test_method_list_with_all_params(self, client: Mixedbread) -> None:
        store = client.stores.list(
            limit=10,
            after="eyJjcmVhdGVkX2F0IjoiMjAyNC0xMi0zMVQyMzo1OTo1OS4wMDBaIiwiaWQiOiJhYmMxMjMifQ==",
            before="eyJjcmVhdGVkX2F0IjoiMjAyNC0xMi0zMVQyMzo1OTo1OS4wMDBaIiwiaWQiOiJhYmMxMjMifQ==",
            include_total=False,
            q="x",
            tags=["string"],
        )
        assert_matches_type(SyncCursor[Store], store, path=["response"])

    @parametrize
    def test_raw_response_list(self, client: Mixedbread) -> None:
        response = client.stores.with_raw_response.list()

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        store = response.parse()
        assert_matches_type(SyncCursor[Store], store, path=["response"])

    @parametrize
    def test_streaming_response_list(self, client: Mixedbread) -> None:
        with client.stores.with_streaming_response.list() as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            store = response.parse()
            assert_matches_type(SyncCursor[Store], store, path=["response"])

        assert cast(Any, response.is_closed) is True

    @parametrize
    def test_method_delete(self, client: Mixedbread) -> None:
        store = client.stores.delete(
            "store_identifier",
        )
        assert_matches_type(StoreDeleteResponse, store, path=["response"])

    @parametrize
    def test_raw_response_delete(self, client: Mixedbread) -> None:
        response = client.stores.with_raw_response.delete(
            "store_identifier",
        )

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        store = response.parse()
        assert_matches_type(StoreDeleteResponse, store, path=["response"])

    @parametrize
    def test_streaming_response_delete(self, client: Mixedbread) -> None:
        with client.stores.with_streaming_response.delete(
            "store_identifier",
        ) as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            store = response.parse()
            assert_matches_type(StoreDeleteResponse, store, path=["response"])

        assert cast(Any, response.is_closed) is True

    @parametrize
    def test_path_params_delete(self, client: Mixedbread) -> None:
        with pytest.raises(ValueError, match=r"Expected a non-empty value for `store_identifier` but received ''"):
            client.stores.with_raw_response.delete(
                "",
            )

    @parametrize
    def test_method_copy(self, client: Mixedbread) -> None:
        store = client.stores.copy(
            store_identifier="store_identifier",
            name="technical-documentation-copy",
        )
        assert_matches_type(Store, store, path=["response"])

    @parametrize
    def test_method_copy_with_all_params(self, client: Mixedbread) -> None:
        store = client.stores.copy(
            store_identifier="store_identifier",
            name="technical-documentation-copy",
            description="description",
            metadata={},
            tags=["string"],
        )
        assert_matches_type(Store, store, path=["response"])

    @parametrize
    def test_raw_response_copy(self, client: Mixedbread) -> None:
        response = client.stores.with_raw_response.copy(
            store_identifier="store_identifier",
            name="technical-documentation-copy",
        )

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        store = response.parse()
        assert_matches_type(Store, store, path=["response"])

    @parametrize
    def test_streaming_response_copy(self, client: Mixedbread) -> None:
        with client.stores.with_streaming_response.copy(
            store_identifier="store_identifier",
            name="technical-documentation-copy",
        ) as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            store = response.parse()
            assert_matches_type(Store, store, path=["response"])

        assert cast(Any, response.is_closed) is True

    @parametrize
    def test_path_params_copy(self, client: Mixedbread) -> None:
        with pytest.raises(ValueError, match=r"Expected a non-empty value for `store_identifier` but received ''"):
            client.stores.with_raw_response.copy(
                store_identifier="",
                name="technical-documentation-copy",
            )

    @parametrize
    def test_method_decide(self, client: Mixedbread) -> None:
        store = client.stores.decide(
            store_identifiers=["string"],
            questions={
                "foo": {
                    "type": "noul",
                    "instructions": "x",
                },
            },
        )
        assert_matches_type(StoreDecideResponse, store, path=["response"])

    @parametrize
    def test_method_decide_with_all_params(self, client: Mixedbread) -> None:
        store = client.stores.decide(
            store_identifiers=["string"],
            filters={
                "all": [
                    {
                        "key": "price",
                        "operator": "gt",
                        "value": "100",
                    },
                    {
                        "key": "color",
                        "operator": "eq",
                        "value": "red",
                    },
                ],
                "any": [
                    {
                        "key": "price",
                        "operator": "gt",
                        "value": "100",
                    },
                    {
                        "key": "color",
                        "operator": "eq",
                        "value": "red",
                    },
                ],
                "none": [
                    {
                        "key": "price",
                        "operator": "gt",
                        "value": "100",
                    },
                    {
                        "key": "color",
                        "operator": "eq",
                        "value": "red",
                    },
                ],
            },
            file_ids=["123e4567-e89b-12d3-a456-426614174000", "123e4567-e89b-12d3-a456-426614174001"],
            top_k=1,
            search_options={
                "score_threshold": 0,
                "rewrite_query": True,
                "rerank": True,
                "agentic": True,
                "return_metadata": True,
                "distinct": {
                    "field": "file_id",
                    "per_value": 1,
                },
                "candidates_per_store": 3,
            },
            state={"vendor": "Acme Inc"},
            questions={
                "foo": {
                    "type": "noul",
                    "instructions": "x",
                },
            },
        )
        assert_matches_type(StoreDecideResponse, store, path=["response"])

    @parametrize
    def test_raw_response_decide(self, client: Mixedbread) -> None:
        response = client.stores.with_raw_response.decide(
            store_identifiers=["string"],
            questions={
                "foo": {
                    "type": "noul",
                    "instructions": "x",
                },
            },
        )

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        store = response.parse()
        assert_matches_type(StoreDecideResponse, store, path=["response"])

    @parametrize
    def test_streaming_response_decide(self, client: Mixedbread) -> None:
        with client.stores.with_streaming_response.decide(
            store_identifiers=["string"],
            questions={
                "foo": {
                    "type": "noul",
                    "instructions": "x",
                },
            },
        ) as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            store = response.parse()
            assert_matches_type(StoreDecideResponse, store, path=["response"])

        assert cast(Any, response.is_closed) is True

    @parametrize
    def test_method_grep(self, client: Mixedbread) -> None:
        store = client.stores.grep(
            store_identifiers=["string"],
            pattern="ERR-\\d{4}",
        )
        assert_matches_type(StoreGrepResponse, store, path=["response"])

    @parametrize
    def test_method_grep_with_all_params(self, client: Mixedbread) -> None:
        store = client.stores.grep(
            x_mxbai_tool_ticket="X-Mxbai-Tool-Ticket",
            store_identifiers=["string"],
            filters={
                "all": [
                    {
                        "key": "price",
                        "operator": "gt",
                        "value": "100",
                    },
                    {
                        "key": "color",
                        "operator": "eq",
                        "value": "red",
                    },
                ],
                "any": [
                    {
                        "key": "price",
                        "operator": "gt",
                        "value": "100",
                    },
                    {
                        "key": "color",
                        "operator": "eq",
                        "value": "red",
                    },
                ],
                "none": [
                    {
                        "key": "price",
                        "operator": "gt",
                        "value": "100",
                    },
                    {
                        "key": "color",
                        "operator": "eq",
                        "value": "red",
                    },
                ],
            },
            file_ids=["123e4567-e89b-12d3-a456-426614174000", "123e4567-e89b-12d3-a456-426614174001"],
            top_k=1,
            pattern="ERR-\\d{4}",
            targets=["text"],
            case_sensitive=True,
            return_metadata=True,
        )
        assert_matches_type(StoreGrepResponse, store, path=["response"])

    @parametrize
    def test_raw_response_grep(self, client: Mixedbread) -> None:
        response = client.stores.with_raw_response.grep(
            store_identifiers=["string"],
            pattern="ERR-\\d{4}",
        )

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        store = response.parse()
        assert_matches_type(StoreGrepResponse, store, path=["response"])

    @parametrize
    def test_streaming_response_grep(self, client: Mixedbread) -> None:
        with client.stores.with_streaming_response.grep(
            store_identifiers=["string"],
            pattern="ERR-\\d{4}",
        ) as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            store = response.parse()
            assert_matches_type(StoreGrepResponse, store, path=["response"])

        assert cast(Any, response.is_closed) is True

    @parametrize
    def test_method_list_chunks(self, client: Mixedbread) -> None:
        store = client.stores.list_chunks(
            store_identifiers=["string"],
        )
        assert_matches_type(StoreListChunksResponse, store, path=["response"])

    @parametrize
    def test_method_list_chunks_with_all_params(self, client: Mixedbread) -> None:
        store = client.stores.list_chunks(
            store_identifiers=["string"],
            filters={
                "all": [
                    {
                        "key": "price",
                        "operator": "gt",
                        "value": "100",
                    },
                    {
                        "key": "color",
                        "operator": "eq",
                        "value": "red",
                    },
                ],
                "any": [
                    {
                        "key": "price",
                        "operator": "gt",
                        "value": "100",
                    },
                    {
                        "key": "color",
                        "operator": "eq",
                        "value": "red",
                    },
                ],
                "none": [
                    {
                        "key": "price",
                        "operator": "gt",
                        "value": "100",
                    },
                    {
                        "key": "color",
                        "operator": "eq",
                        "value": "red",
                    },
                ],
            },
            file_ids=["123e4567-e89b-12d3-a456-426614174000", "123e4567-e89b-12d3-a456-426614174001"],
            top_k=1,
            sort_by="price",
            search_options={
                "score_threshold": 0,
                "rewrite_query": True,
                "rerank": True,
                "agentic": True,
                "return_metadata": True,
                "distinct": {
                    "field": "file_id",
                    "per_value": 1,
                },
                "candidates_per_store": 3,
            },
        )
        assert_matches_type(StoreListChunksResponse, store, path=["response"])

    @parametrize
    def test_raw_response_list_chunks(self, client: Mixedbread) -> None:
        response = client.stores.with_raw_response.list_chunks(
            store_identifiers=["string"],
        )

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        store = response.parse()
        assert_matches_type(StoreListChunksResponse, store, path=["response"])

    @parametrize
    def test_streaming_response_list_chunks(self, client: Mixedbread) -> None:
        with client.stores.with_streaming_response.list_chunks(
            store_identifiers=["string"],
        ) as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            store = response.parse()
            assert_matches_type(StoreListChunksResponse, store, path=["response"])

        assert cast(Any, response.is_closed) is True

    @parametrize
    def test_method_metadata_facets(self, client: Mixedbread) -> None:
        store = client.stores.metadata_facets(
            store_identifiers=["string"],
        )
        assert_matches_type(StoreMetadataFacetsResponse, store, path=["response"])

    @parametrize
    def test_method_metadata_facets_with_all_params(self, client: Mixedbread) -> None:
        store = client.stores.metadata_facets(
            store_identifiers=["string"],
            filters={
                "all": [
                    {
                        "key": "price",
                        "operator": "gt",
                        "value": "100",
                    },
                    {
                        "key": "color",
                        "operator": "eq",
                        "value": "red",
                    },
                ],
                "any": [
                    {
                        "key": "price",
                        "operator": "gt",
                        "value": "100",
                    },
                    {
                        "key": "color",
                        "operator": "eq",
                        "value": "red",
                    },
                ],
                "none": [
                    {
                        "key": "price",
                        "operator": "gt",
                        "value": "100",
                    },
                    {
                        "key": "color",
                        "operator": "eq",
                        "value": "red",
                    },
                ],
            },
            file_ids=["123e4567-e89b-12d3-a456-426614174000", "123e4567-e89b-12d3-a456-426614174001"],
            query="how to configure SSL",
            top_k=1,
            search_options={
                "score_threshold": 0,
                "rewrite_query": True,
                "rerank": True,
                "agentic": True,
                "return_metadata": True,
                "distinct": {
                    "field": "file_id",
                    "per_value": 1,
                },
                "candidates_per_store": 3,
            },
            facets=["author", "year", "author.name"],
            max_fields=1,
            max_values_per_field=1,
            max_files=1,
        )
        assert_matches_type(StoreMetadataFacetsResponse, store, path=["response"])

    @parametrize
    def test_raw_response_metadata_facets(self, client: Mixedbread) -> None:
        response = client.stores.with_raw_response.metadata_facets(
            store_identifiers=["string"],
        )

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        store = response.parse()
        assert_matches_type(StoreMetadataFacetsResponse, store, path=["response"])

    @parametrize
    def test_streaming_response_metadata_facets(self, client: Mixedbread) -> None:
        with client.stores.with_streaming_response.metadata_facets(
            store_identifiers=["string"],
        ) as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            store = response.parse()
            assert_matches_type(StoreMetadataFacetsResponse, store, path=["response"])

        assert cast(Any, response.is_closed) is True

    @parametrize
    def test_method_question_answering(self, client: Mixedbread) -> None:
        store = client.stores.question_answering(
            store_identifiers=["string"],
        )
        assert_matches_type(StoreQuestionAnsweringResponse, store, path=["response"])

    @parametrize
    def test_method_question_answering_with_all_params(self, client: Mixedbread) -> None:
        store = client.stores.question_answering(
            store_identifiers=["string"],
            filters={
                "all": [
                    {
                        "key": "price",
                        "operator": "gt",
                        "value": "100",
                    },
                    {
                        "key": "color",
                        "operator": "eq",
                        "value": "red",
                    },
                ],
                "any": [
                    {
                        "key": "price",
                        "operator": "gt",
                        "value": "100",
                    },
                    {
                        "key": "color",
                        "operator": "eq",
                        "value": "red",
                    },
                ],
                "none": [
                    {
                        "key": "price",
                        "operator": "gt",
                        "value": "100",
                    },
                    {
                        "key": "color",
                        "operator": "eq",
                        "value": "red",
                    },
                ],
            },
            file_ids=["123e4567-e89b-12d3-a456-426614174000", "123e4567-e89b-12d3-a456-426614174001"],
            query="x",
            top_k=1,
            search_options={
                "score_threshold": 0,
                "rewrite_query": True,
                "rerank": True,
                "agentic": True,
                "return_metadata": True,
                "distinct": {
                    "field": "file_id",
                    "per_value": 1,
                },
                "candidates_per_store": 3,
            },
            stream=True,
            instructions="x",
            qa_options={
                "cite": True,
                "multimodal": True,
            },
        )
        assert_matches_type(StoreQuestionAnsweringResponse, store, path=["response"])

    @parametrize
    def test_raw_response_question_answering(self, client: Mixedbread) -> None:
        response = client.stores.with_raw_response.question_answering(
            store_identifiers=["string"],
        )

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        store = response.parse()
        assert_matches_type(StoreQuestionAnsweringResponse, store, path=["response"])

    @parametrize
    def test_streaming_response_question_answering(self, client: Mixedbread) -> None:
        with client.stores.with_streaming_response.question_answering(
            store_identifiers=["string"],
        ) as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            store = response.parse()
            assert_matches_type(StoreQuestionAnsweringResponse, store, path=["response"])

        assert cast(Any, response.is_closed) is True

    @parametrize
    def test_method_search(self, client: Mixedbread) -> None:
        store = client.stores.search(
            store_identifiers=["string"],
            query="how to configure SSL",
        )
        assert_matches_type(StoreSearchResponse, store, path=["response"])

    @parametrize
    def test_method_search_with_all_params(self, client: Mixedbread) -> None:
        store = client.stores.search(
            x_mxbai_tool_ticket="X-Mxbai-Tool-Ticket",
            store_identifiers=["string"],
            filters={
                "all": [
                    {
                        "key": "price",
                        "operator": "gt",
                        "value": "100",
                    },
                    {
                        "key": "color",
                        "operator": "eq",
                        "value": "red",
                    },
                ],
                "any": [
                    {
                        "key": "price",
                        "operator": "gt",
                        "value": "100",
                    },
                    {
                        "key": "color",
                        "operator": "eq",
                        "value": "red",
                    },
                ],
                "none": [
                    {
                        "key": "price",
                        "operator": "gt",
                        "value": "100",
                    },
                    {
                        "key": "color",
                        "operator": "eq",
                        "value": "red",
                    },
                ],
            },
            file_ids=["123e4567-e89b-12d3-a456-426614174000", "123e4567-e89b-12d3-a456-426614174001"],
            query="how to configure SSL",
            top_k=1,
            search_options={
                "score_threshold": 0,
                "rewrite_query": True,
                "rerank": True,
                "agentic": True,
                "return_metadata": True,
                "distinct": {
                    "field": "file_id",
                    "per_value": 1,
                },
                "candidates_per_store": 3,
            },
            stream=True,
        )
        assert_matches_type(StoreSearchResponse, store, path=["response"])

    @parametrize
    def test_raw_response_search(self, client: Mixedbread) -> None:
        response = client.stores.with_raw_response.search(
            store_identifiers=["string"],
            query="how to configure SSL",
        )

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        store = response.parse()
        assert_matches_type(StoreSearchResponse, store, path=["response"])

    @parametrize
    def test_streaming_response_search(self, client: Mixedbread) -> None:
        with client.stores.with_streaming_response.search(
            store_identifiers=["string"],
            query="how to configure SSL",
        ) as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            store = response.parse()
            assert_matches_type(StoreSearchResponse, store, path=["response"])

        assert cast(Any, response.is_closed) is True


class TestAsyncStores:
    parametrize = pytest.mark.parametrize(
        "async_client", [False, True, {"http_client": "aiohttp"}], indirect=True, ids=["loose", "strict", "aiohttp"]
    )

    @parametrize
    async def test_method_create(self, async_client: AsyncMixedbread) -> None:
        store = await async_client.stores.create(
            name="technical-documentation",
        )
        assert_matches_type(Store, store, path=["response"])

    @parametrize
    async def test_method_create_with_all_params(self, async_client: AsyncMixedbread) -> None:
        store = await async_client.stores.create(
            name="technical-documentation",
            description="Contains technical specifications and guides",
            is_public=False,
            license="license",
            expires_after={
                "anchor": "last_active_at",
                "days": 0,
            },
            metadata={},
            tags=["production", "docs"],
            config={
                "contextualization": True,
                "keep_chunk_files": True,
            },
            file_ids=["182bd5e5-6e1a-4fe4-a799-aa6d9a6ab26e"],
        )
        assert_matches_type(Store, store, path=["response"])

    @parametrize
    async def test_raw_response_create(self, async_client: AsyncMixedbread) -> None:
        response = await async_client.stores.with_raw_response.create(
            name="technical-documentation",
        )

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        store = await response.parse()
        assert_matches_type(Store, store, path=["response"])

    @parametrize
    async def test_streaming_response_create(self, async_client: AsyncMixedbread) -> None:
        async with async_client.stores.with_streaming_response.create(
            name="technical-documentation",
        ) as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            store = await response.parse()
            assert_matches_type(Store, store, path=["response"])

        assert cast(Any, response.is_closed) is True

    @parametrize
    async def test_method_retrieve(self, async_client: AsyncMixedbread) -> None:
        store = await async_client.stores.retrieve(
            "store_identifier",
        )
        assert_matches_type(Store, store, path=["response"])

    @parametrize
    async def test_raw_response_retrieve(self, async_client: AsyncMixedbread) -> None:
        response = await async_client.stores.with_raw_response.retrieve(
            "store_identifier",
        )

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        store = await response.parse()
        assert_matches_type(Store, store, path=["response"])

    @parametrize
    async def test_streaming_response_retrieve(self, async_client: AsyncMixedbread) -> None:
        async with async_client.stores.with_streaming_response.retrieve(
            "store_identifier",
        ) as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            store = await response.parse()
            assert_matches_type(Store, store, path=["response"])

        assert cast(Any, response.is_closed) is True

    @parametrize
    async def test_path_params_retrieve(self, async_client: AsyncMixedbread) -> None:
        with pytest.raises(ValueError, match=r"Expected a non-empty value for `store_identifier` but received ''"):
            await async_client.stores.with_raw_response.retrieve(
                "",
            )

    @parametrize
    async def test_method_update(self, async_client: AsyncMixedbread) -> None:
        store = await async_client.stores.update(
            store_identifier="store_identifier",
        )
        assert_matches_type(Store, store, path=["response"])

    @parametrize
    async def test_method_update_with_all_params(self, async_client: AsyncMixedbread) -> None:
        store = await async_client.stores.update(
            store_identifier="store_identifier",
            name="x",
            description="description",
            is_public=True,
            license="license",
            expires_after={
                "anchor": "last_active_at",
                "days": 0,
            },
            metadata={},
            tags=["string"],
            config={"keep_chunk_files": True},
        )
        assert_matches_type(Store, store, path=["response"])

    @parametrize
    async def test_raw_response_update(self, async_client: AsyncMixedbread) -> None:
        response = await async_client.stores.with_raw_response.update(
            store_identifier="store_identifier",
        )

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        store = await response.parse()
        assert_matches_type(Store, store, path=["response"])

    @parametrize
    async def test_streaming_response_update(self, async_client: AsyncMixedbread) -> None:
        async with async_client.stores.with_streaming_response.update(
            store_identifier="store_identifier",
        ) as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            store = await response.parse()
            assert_matches_type(Store, store, path=["response"])

        assert cast(Any, response.is_closed) is True

    @parametrize
    async def test_path_params_update(self, async_client: AsyncMixedbread) -> None:
        with pytest.raises(ValueError, match=r"Expected a non-empty value for `store_identifier` but received ''"):
            await async_client.stores.with_raw_response.update(
                store_identifier="",
            )

    @parametrize
    async def test_method_list(self, async_client: AsyncMixedbread) -> None:
        store = await async_client.stores.list()
        assert_matches_type(AsyncCursor[Store], store, path=["response"])

    @parametrize
    async def test_method_list_with_all_params(self, async_client: AsyncMixedbread) -> None:
        store = await async_client.stores.list(
            limit=10,
            after="eyJjcmVhdGVkX2F0IjoiMjAyNC0xMi0zMVQyMzo1OTo1OS4wMDBaIiwiaWQiOiJhYmMxMjMifQ==",
            before="eyJjcmVhdGVkX2F0IjoiMjAyNC0xMi0zMVQyMzo1OTo1OS4wMDBaIiwiaWQiOiJhYmMxMjMifQ==",
            include_total=False,
            q="x",
            tags=["string"],
        )
        assert_matches_type(AsyncCursor[Store], store, path=["response"])

    @parametrize
    async def test_raw_response_list(self, async_client: AsyncMixedbread) -> None:
        response = await async_client.stores.with_raw_response.list()

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        store = await response.parse()
        assert_matches_type(AsyncCursor[Store], store, path=["response"])

    @parametrize
    async def test_streaming_response_list(self, async_client: AsyncMixedbread) -> None:
        async with async_client.stores.with_streaming_response.list() as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            store = await response.parse()
            assert_matches_type(AsyncCursor[Store], store, path=["response"])

        assert cast(Any, response.is_closed) is True

    @parametrize
    async def test_method_delete(self, async_client: AsyncMixedbread) -> None:
        store = await async_client.stores.delete(
            "store_identifier",
        )
        assert_matches_type(StoreDeleteResponse, store, path=["response"])

    @parametrize
    async def test_raw_response_delete(self, async_client: AsyncMixedbread) -> None:
        response = await async_client.stores.with_raw_response.delete(
            "store_identifier",
        )

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        store = await response.parse()
        assert_matches_type(StoreDeleteResponse, store, path=["response"])

    @parametrize
    async def test_streaming_response_delete(self, async_client: AsyncMixedbread) -> None:
        async with async_client.stores.with_streaming_response.delete(
            "store_identifier",
        ) as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            store = await response.parse()
            assert_matches_type(StoreDeleteResponse, store, path=["response"])

        assert cast(Any, response.is_closed) is True

    @parametrize
    async def test_path_params_delete(self, async_client: AsyncMixedbread) -> None:
        with pytest.raises(ValueError, match=r"Expected a non-empty value for `store_identifier` but received ''"):
            await async_client.stores.with_raw_response.delete(
                "",
            )

    @parametrize
    async def test_method_copy(self, async_client: AsyncMixedbread) -> None:
        store = await async_client.stores.copy(
            store_identifier="store_identifier",
            name="technical-documentation-copy",
        )
        assert_matches_type(Store, store, path=["response"])

    @parametrize
    async def test_method_copy_with_all_params(self, async_client: AsyncMixedbread) -> None:
        store = await async_client.stores.copy(
            store_identifier="store_identifier",
            name="technical-documentation-copy",
            description="description",
            metadata={},
            tags=["string"],
        )
        assert_matches_type(Store, store, path=["response"])

    @parametrize
    async def test_raw_response_copy(self, async_client: AsyncMixedbread) -> None:
        response = await async_client.stores.with_raw_response.copy(
            store_identifier="store_identifier",
            name="technical-documentation-copy",
        )

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        store = await response.parse()
        assert_matches_type(Store, store, path=["response"])

    @parametrize
    async def test_streaming_response_copy(self, async_client: AsyncMixedbread) -> None:
        async with async_client.stores.with_streaming_response.copy(
            store_identifier="store_identifier",
            name="technical-documentation-copy",
        ) as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            store = await response.parse()
            assert_matches_type(Store, store, path=["response"])

        assert cast(Any, response.is_closed) is True

    @parametrize
    async def test_path_params_copy(self, async_client: AsyncMixedbread) -> None:
        with pytest.raises(ValueError, match=r"Expected a non-empty value for `store_identifier` but received ''"):
            await async_client.stores.with_raw_response.copy(
                store_identifier="",
                name="technical-documentation-copy",
            )

    @parametrize
    async def test_method_decide(self, async_client: AsyncMixedbread) -> None:
        store = await async_client.stores.decide(
            store_identifiers=["string"],
            questions={
                "foo": {
                    "type": "noul",
                    "instructions": "x",
                },
            },
        )
        assert_matches_type(StoreDecideResponse, store, path=["response"])

    @parametrize
    async def test_method_decide_with_all_params(self, async_client: AsyncMixedbread) -> None:
        store = await async_client.stores.decide(
            store_identifiers=["string"],
            filters={
                "all": [
                    {
                        "key": "price",
                        "operator": "gt",
                        "value": "100",
                    },
                    {
                        "key": "color",
                        "operator": "eq",
                        "value": "red",
                    },
                ],
                "any": [
                    {
                        "key": "price",
                        "operator": "gt",
                        "value": "100",
                    },
                    {
                        "key": "color",
                        "operator": "eq",
                        "value": "red",
                    },
                ],
                "none": [
                    {
                        "key": "price",
                        "operator": "gt",
                        "value": "100",
                    },
                    {
                        "key": "color",
                        "operator": "eq",
                        "value": "red",
                    },
                ],
            },
            file_ids=["123e4567-e89b-12d3-a456-426614174000", "123e4567-e89b-12d3-a456-426614174001"],
            top_k=1,
            search_options={
                "score_threshold": 0,
                "rewrite_query": True,
                "rerank": True,
                "agentic": True,
                "return_metadata": True,
                "distinct": {
                    "field": "file_id",
                    "per_value": 1,
                },
                "candidates_per_store": 3,
            },
            state={"vendor": "Acme Inc"},
            questions={
                "foo": {
                    "type": "noul",
                    "instructions": "x",
                },
            },
        )
        assert_matches_type(StoreDecideResponse, store, path=["response"])

    @parametrize
    async def test_raw_response_decide(self, async_client: AsyncMixedbread) -> None:
        response = await async_client.stores.with_raw_response.decide(
            store_identifiers=["string"],
            questions={
                "foo": {
                    "type": "noul",
                    "instructions": "x",
                },
            },
        )

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        store = await response.parse()
        assert_matches_type(StoreDecideResponse, store, path=["response"])

    @parametrize
    async def test_streaming_response_decide(self, async_client: AsyncMixedbread) -> None:
        async with async_client.stores.with_streaming_response.decide(
            store_identifiers=["string"],
            questions={
                "foo": {
                    "type": "noul",
                    "instructions": "x",
                },
            },
        ) as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            store = await response.parse()
            assert_matches_type(StoreDecideResponse, store, path=["response"])

        assert cast(Any, response.is_closed) is True

    @parametrize
    async def test_method_grep(self, async_client: AsyncMixedbread) -> None:
        store = await async_client.stores.grep(
            store_identifiers=["string"],
            pattern="ERR-\\d{4}",
        )
        assert_matches_type(StoreGrepResponse, store, path=["response"])

    @parametrize
    async def test_method_grep_with_all_params(self, async_client: AsyncMixedbread) -> None:
        store = await async_client.stores.grep(
            x_mxbai_tool_ticket="X-Mxbai-Tool-Ticket",
            store_identifiers=["string"],
            filters={
                "all": [
                    {
                        "key": "price",
                        "operator": "gt",
                        "value": "100",
                    },
                    {
                        "key": "color",
                        "operator": "eq",
                        "value": "red",
                    },
                ],
                "any": [
                    {
                        "key": "price",
                        "operator": "gt",
                        "value": "100",
                    },
                    {
                        "key": "color",
                        "operator": "eq",
                        "value": "red",
                    },
                ],
                "none": [
                    {
                        "key": "price",
                        "operator": "gt",
                        "value": "100",
                    },
                    {
                        "key": "color",
                        "operator": "eq",
                        "value": "red",
                    },
                ],
            },
            file_ids=["123e4567-e89b-12d3-a456-426614174000", "123e4567-e89b-12d3-a456-426614174001"],
            top_k=1,
            pattern="ERR-\\d{4}",
            targets=["text"],
            case_sensitive=True,
            return_metadata=True,
        )
        assert_matches_type(StoreGrepResponse, store, path=["response"])

    @parametrize
    async def test_raw_response_grep(self, async_client: AsyncMixedbread) -> None:
        response = await async_client.stores.with_raw_response.grep(
            store_identifiers=["string"],
            pattern="ERR-\\d{4}",
        )

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        store = await response.parse()
        assert_matches_type(StoreGrepResponse, store, path=["response"])

    @parametrize
    async def test_streaming_response_grep(self, async_client: AsyncMixedbread) -> None:
        async with async_client.stores.with_streaming_response.grep(
            store_identifiers=["string"],
            pattern="ERR-\\d{4}",
        ) as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            store = await response.parse()
            assert_matches_type(StoreGrepResponse, store, path=["response"])

        assert cast(Any, response.is_closed) is True

    @parametrize
    async def test_method_list_chunks(self, async_client: AsyncMixedbread) -> None:
        store = await async_client.stores.list_chunks(
            store_identifiers=["string"],
        )
        assert_matches_type(StoreListChunksResponse, store, path=["response"])

    @parametrize
    async def test_method_list_chunks_with_all_params(self, async_client: AsyncMixedbread) -> None:
        store = await async_client.stores.list_chunks(
            store_identifiers=["string"],
            filters={
                "all": [
                    {
                        "key": "price",
                        "operator": "gt",
                        "value": "100",
                    },
                    {
                        "key": "color",
                        "operator": "eq",
                        "value": "red",
                    },
                ],
                "any": [
                    {
                        "key": "price",
                        "operator": "gt",
                        "value": "100",
                    },
                    {
                        "key": "color",
                        "operator": "eq",
                        "value": "red",
                    },
                ],
                "none": [
                    {
                        "key": "price",
                        "operator": "gt",
                        "value": "100",
                    },
                    {
                        "key": "color",
                        "operator": "eq",
                        "value": "red",
                    },
                ],
            },
            file_ids=["123e4567-e89b-12d3-a456-426614174000", "123e4567-e89b-12d3-a456-426614174001"],
            top_k=1,
            sort_by="price",
            search_options={
                "score_threshold": 0,
                "rewrite_query": True,
                "rerank": True,
                "agentic": True,
                "return_metadata": True,
                "distinct": {
                    "field": "file_id",
                    "per_value": 1,
                },
                "candidates_per_store": 3,
            },
        )
        assert_matches_type(StoreListChunksResponse, store, path=["response"])

    @parametrize
    async def test_raw_response_list_chunks(self, async_client: AsyncMixedbread) -> None:
        response = await async_client.stores.with_raw_response.list_chunks(
            store_identifiers=["string"],
        )

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        store = await response.parse()
        assert_matches_type(StoreListChunksResponse, store, path=["response"])

    @parametrize
    async def test_streaming_response_list_chunks(self, async_client: AsyncMixedbread) -> None:
        async with async_client.stores.with_streaming_response.list_chunks(
            store_identifiers=["string"],
        ) as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            store = await response.parse()
            assert_matches_type(StoreListChunksResponse, store, path=["response"])

        assert cast(Any, response.is_closed) is True

    @parametrize
    async def test_method_metadata_facets(self, async_client: AsyncMixedbread) -> None:
        store = await async_client.stores.metadata_facets(
            store_identifiers=["string"],
        )
        assert_matches_type(StoreMetadataFacetsResponse, store, path=["response"])

    @parametrize
    async def test_method_metadata_facets_with_all_params(self, async_client: AsyncMixedbread) -> None:
        store = await async_client.stores.metadata_facets(
            store_identifiers=["string"],
            filters={
                "all": [
                    {
                        "key": "price",
                        "operator": "gt",
                        "value": "100",
                    },
                    {
                        "key": "color",
                        "operator": "eq",
                        "value": "red",
                    },
                ],
                "any": [
                    {
                        "key": "price",
                        "operator": "gt",
                        "value": "100",
                    },
                    {
                        "key": "color",
                        "operator": "eq",
                        "value": "red",
                    },
                ],
                "none": [
                    {
                        "key": "price",
                        "operator": "gt",
                        "value": "100",
                    },
                    {
                        "key": "color",
                        "operator": "eq",
                        "value": "red",
                    },
                ],
            },
            file_ids=["123e4567-e89b-12d3-a456-426614174000", "123e4567-e89b-12d3-a456-426614174001"],
            query="how to configure SSL",
            top_k=1,
            search_options={
                "score_threshold": 0,
                "rewrite_query": True,
                "rerank": True,
                "agentic": True,
                "return_metadata": True,
                "distinct": {
                    "field": "file_id",
                    "per_value": 1,
                },
                "candidates_per_store": 3,
            },
            facets=["author", "year", "author.name"],
            max_fields=1,
            max_values_per_field=1,
            max_files=1,
        )
        assert_matches_type(StoreMetadataFacetsResponse, store, path=["response"])

    @parametrize
    async def test_raw_response_metadata_facets(self, async_client: AsyncMixedbread) -> None:
        response = await async_client.stores.with_raw_response.metadata_facets(
            store_identifiers=["string"],
        )

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        store = await response.parse()
        assert_matches_type(StoreMetadataFacetsResponse, store, path=["response"])

    @parametrize
    async def test_streaming_response_metadata_facets(self, async_client: AsyncMixedbread) -> None:
        async with async_client.stores.with_streaming_response.metadata_facets(
            store_identifiers=["string"],
        ) as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            store = await response.parse()
            assert_matches_type(StoreMetadataFacetsResponse, store, path=["response"])

        assert cast(Any, response.is_closed) is True

    @parametrize
    async def test_method_question_answering(self, async_client: AsyncMixedbread) -> None:
        store = await async_client.stores.question_answering(
            store_identifiers=["string"],
        )
        assert_matches_type(StoreQuestionAnsweringResponse, store, path=["response"])

    @parametrize
    async def test_method_question_answering_with_all_params(self, async_client: AsyncMixedbread) -> None:
        store = await async_client.stores.question_answering(
            store_identifiers=["string"],
            filters={
                "all": [
                    {
                        "key": "price",
                        "operator": "gt",
                        "value": "100",
                    },
                    {
                        "key": "color",
                        "operator": "eq",
                        "value": "red",
                    },
                ],
                "any": [
                    {
                        "key": "price",
                        "operator": "gt",
                        "value": "100",
                    },
                    {
                        "key": "color",
                        "operator": "eq",
                        "value": "red",
                    },
                ],
                "none": [
                    {
                        "key": "price",
                        "operator": "gt",
                        "value": "100",
                    },
                    {
                        "key": "color",
                        "operator": "eq",
                        "value": "red",
                    },
                ],
            },
            file_ids=["123e4567-e89b-12d3-a456-426614174000", "123e4567-e89b-12d3-a456-426614174001"],
            query="x",
            top_k=1,
            search_options={
                "score_threshold": 0,
                "rewrite_query": True,
                "rerank": True,
                "agentic": True,
                "return_metadata": True,
                "distinct": {
                    "field": "file_id",
                    "per_value": 1,
                },
                "candidates_per_store": 3,
            },
            stream=True,
            instructions="x",
            qa_options={
                "cite": True,
                "multimodal": True,
            },
        )
        assert_matches_type(StoreQuestionAnsweringResponse, store, path=["response"])

    @parametrize
    async def test_raw_response_question_answering(self, async_client: AsyncMixedbread) -> None:
        response = await async_client.stores.with_raw_response.question_answering(
            store_identifiers=["string"],
        )

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        store = await response.parse()
        assert_matches_type(StoreQuestionAnsweringResponse, store, path=["response"])

    @parametrize
    async def test_streaming_response_question_answering(self, async_client: AsyncMixedbread) -> None:
        async with async_client.stores.with_streaming_response.question_answering(
            store_identifiers=["string"],
        ) as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            store = await response.parse()
            assert_matches_type(StoreQuestionAnsweringResponse, store, path=["response"])

        assert cast(Any, response.is_closed) is True

    @parametrize
    async def test_method_search(self, async_client: AsyncMixedbread) -> None:
        store = await async_client.stores.search(
            store_identifiers=["string"],
            query="how to configure SSL",
        )
        assert_matches_type(StoreSearchResponse, store, path=["response"])

    @parametrize
    async def test_method_search_with_all_params(self, async_client: AsyncMixedbread) -> None:
        store = await async_client.stores.search(
            x_mxbai_tool_ticket="X-Mxbai-Tool-Ticket",
            store_identifiers=["string"],
            filters={
                "all": [
                    {
                        "key": "price",
                        "operator": "gt",
                        "value": "100",
                    },
                    {
                        "key": "color",
                        "operator": "eq",
                        "value": "red",
                    },
                ],
                "any": [
                    {
                        "key": "price",
                        "operator": "gt",
                        "value": "100",
                    },
                    {
                        "key": "color",
                        "operator": "eq",
                        "value": "red",
                    },
                ],
                "none": [
                    {
                        "key": "price",
                        "operator": "gt",
                        "value": "100",
                    },
                    {
                        "key": "color",
                        "operator": "eq",
                        "value": "red",
                    },
                ],
            },
            file_ids=["123e4567-e89b-12d3-a456-426614174000", "123e4567-e89b-12d3-a456-426614174001"],
            query="how to configure SSL",
            top_k=1,
            search_options={
                "score_threshold": 0,
                "rewrite_query": True,
                "rerank": True,
                "agentic": True,
                "return_metadata": True,
                "distinct": {
                    "field": "file_id",
                    "per_value": 1,
                },
                "candidates_per_store": 3,
            },
            stream=True,
        )
        assert_matches_type(StoreSearchResponse, store, path=["response"])

    @parametrize
    async def test_raw_response_search(self, async_client: AsyncMixedbread) -> None:
        response = await async_client.stores.with_raw_response.search(
            store_identifiers=["string"],
            query="how to configure SSL",
        )

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        store = await response.parse()
        assert_matches_type(StoreSearchResponse, store, path=["response"])

    @parametrize
    async def test_streaming_response_search(self, async_client: AsyncMixedbread) -> None:
        async with async_client.stores.with_streaming_response.search(
            store_identifiers=["string"],
            query="how to configure SSL",
        ) as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            store = await response.parse()
            assert_matches_type(StoreSearchResponse, store, path=["response"])

        assert cast(Any, response.is_closed) is True
