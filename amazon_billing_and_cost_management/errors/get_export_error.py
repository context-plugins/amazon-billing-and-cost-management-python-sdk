from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

GetExportErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _GetExportError:
    def map(self, status_code: int, content: bytes) -> GetExportErrorBody:
        match status_code:
            case 400 | 404 | 429 | 500:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


get_export_error_mapper: Final[ErrorMapper[GetExportErrorBody]] = _GetExportError()
