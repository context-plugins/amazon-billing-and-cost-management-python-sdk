from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

GetTagsErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _GetTagsError:
    def map(self, status_code: int, content: bytes) -> GetTagsErrorBody:
        match status_code:
            case 400 | 404:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


get_tags_error_mapper: Final[ErrorMapper[GetTagsErrorBody]] = _GetTagsError()
