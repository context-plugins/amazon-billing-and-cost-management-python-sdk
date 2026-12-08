from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

GetEnterpriseSupportContractDetailsErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _GetEnterpriseSupportContractDetailsError:
    def map(self, status_code: int, content: bytes) -> GetEnterpriseSupportContractDetailsErrorBody:
        match status_code:
            case 400 | 403 | 404 | 429 | 500:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


get_enterprise_support_contract_details_error_mapper: Final[
    ErrorMapper[GetEnterpriseSupportContractDetailsErrorBody]
] = _GetEnterpriseSupportContractDetailsError()
