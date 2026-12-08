from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

CreateExportErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _CreateExportError:
    def map(self, status_code: int, content: bytes) -> CreateExportErrorBody:
        match status_code:
            case 400 | 402 | 403 | 429 | 500:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


create_export_error_mapper: Final[ErrorMapper[CreateExportErrorBody]] = _CreateExportError()
