from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

GetAttributeValuesErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _GetAttributeValuesError:
    def map(self, status_code: int, content: bytes) -> GetAttributeValuesErrorBody:
        match status_code:
            case 400 | 401 | 429 | 500:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


get_attribute_values_error_mapper: Final[ErrorMapper[GetAttributeValuesErrorBody]] = _GetAttributeValuesError()
