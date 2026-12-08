from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

GetBillingViewErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _GetBillingViewError:
    def map(self, status_code: int, content: bytes) -> GetBillingViewErrorBody:
        match status_code:
            case 400 | 403 | 404 | 429 | 500:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


get_billing_view_error_mapper: Final[ErrorMapper[GetBillingViewErrorBody]] = _GetBillingViewError()
