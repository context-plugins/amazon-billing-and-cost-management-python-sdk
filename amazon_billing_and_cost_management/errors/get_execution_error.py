from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

GetExecutionErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _GetExecutionError:
    def map(self, status_code: int, content: bytes) -> GetExecutionErrorBody:
        match status_code:
            case 400 | 404 | 429 | 500:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


get_execution_error_mapper: Final[ErrorMapper[GetExecutionErrorBody]] = _GetExecutionError()
