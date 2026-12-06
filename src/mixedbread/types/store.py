# File generated from our OpenAPI spec by sdkgen. See CONTRIBUTING.md for details.

from typing import List, Optional
from datetime import datetime
from typing_extensions import Literal

from .._models import BaseModel
from .file_counts import FileCounts
from .store_config import StoreConfig
from .expires_after import ExpiresAfter

__all__ = ["Store", "CopyState"]


class CopyState(BaseModel):
    """Set while the store is being copied from or into, and when a copy into it failed"""

    role: Literal["source", "target"]
    """Whether this store is the source or the target of the copy"""

    status: Literal["in_progress", "failed"]
    """Status of the copy"""

    peer_store_id: str
    """ID of the other store of the copy"""

    started_at: datetime
    """When the copy started"""

    error: Optional[str] = None
    """Why the copy failed"""


class Store(BaseModel):
    """Model representing a store with its base configuration."""

    id: str
    """Unique identifier for the store"""

    name: str
    """Name of the store"""

    description: Optional[str] = None
    """Detailed description of the store's purpose and contents"""

    is_public: bool
    """Whether the store can be accessed by anyone with valid login credentials"""

    license: Optional[str] = None
    """The license under which the store's content may be used"""

    metadata: Optional[object] = None
    """Additional metadata associated with the store"""

    tags: List[str]
    """Tags that organize the store and scope access to it"""

    config: Optional[StoreConfig] = None
    """Configuration settings for the store"""

    bucket_id: Optional[str] = None
    """Customer bucket backing this store's storage; null = platform default"""

    file_counts: FileCounts
    """Counts of files in different states"""

    expires_after: Optional[ExpiresAfter] = None
    """Optional expiration policy"""

    status: Literal["expired", "in_progress", "completed", "failed"]
    """Processing status of the store"""

    created_at: datetime
    """Timestamp when the store was created"""

    updated_at: datetime
    """Timestamp when the store was last updated"""

    last_active_at: Optional[datetime] = None
    """Timestamp when the store was last used"""

    usage_bytes: int
    """Total storage usage in bytes"""

    usage_tokens: int
    """Total storage usage in tokens"""

    expires_at: Optional[datetime] = None
    """Optional expiration timestamp for the store"""

    copy_state: Optional[CopyState] = None
    """Set while the store is being copied from or into, and when a copy into it failed"""

    object: Literal["store"]
    """Type of the object"""
