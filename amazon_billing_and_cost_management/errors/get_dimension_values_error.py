from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

GetDimensionValuesErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _GetDimensionValuesError:
    def map(self, status_code: int, content: bytes) -> GetDimensionValuesErrorBody:
        match status_code:
            case 400 | 404:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


get_dimension_values_error_mapper: Final[ErrorMapper[GetDimensionValuesErrorBody]] = _GetDimensionValuesError()
