from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

DeleteBillingViewErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _DeleteBillingViewError:
    def map(self, status_code: int, content: bytes) -> DeleteBillingViewErrorBody:
        match status_code:
            case 400 | 403 | 409 | 429 | 500:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


delete_billing_view_error_mapper: Final[ErrorMapper[DeleteBillingViewErrorBody]] = _DeleteBillingViewError()
