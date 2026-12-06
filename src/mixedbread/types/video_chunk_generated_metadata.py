# File generated from our OpenAPI spec by sdkgen. See CONTRIBUTING.md for details.

from typing import TYPE_CHECKING, Dict, List, Optional
from typing_extensions import Literal

from pydantic import Field as FieldInfo

from .._models import BaseModel

__all__ = ["VideoChunkGeneratedMetadata", "SpeakerTurn"]


class SpeakerTurn(BaseModel):
    speaker: Optional[str] = None

    text: str

    start_time_seconds: Optional[float] = None
    """Seconds from the start of the file, like the chunk's own `start_time_seconds`."""

    end_time_seconds: Optional[float] = None


class VideoChunkGeneratedMetadata(BaseModel):
    type: Optional[Literal["video"]] = None

    file_type: Optional[str] = None

    file_size: Optional[int] = None

    total_duration_seconds: Optional[float] = None

    fps: Optional[float] = None

    width: Optional[int] = None

    height: Optional[int] = None

    frame_count: Optional[int] = None

    has_audio_stream: Optional[bool] = None

    bpm: Optional[int] = None

    speakers: Optional[List[str]] = None
    """Set when the whole file was transcribed with speaker labels; absent otherwise."""

    speaker_count: Optional[int] = None

    speaker_turns: Optional[List[SpeakerTurn]] = None

    file_extension: Optional[str] = None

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
