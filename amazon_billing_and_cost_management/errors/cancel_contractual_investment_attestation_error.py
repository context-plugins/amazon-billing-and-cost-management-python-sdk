from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

CancelContractualInvestmentAttestationErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _CancelContractualInvestmentAttestationError:
    def map(self, status_code: int, content: bytes) -> CancelContractualInvestmentAttestationErrorBody:
        match status_code:
            case 400 | 403 | 404 | 409 | 429 | 500:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


cancel_contractual_investment_attestation_error_mapper: Final[
    ErrorMapper[CancelContractualInvestmentAttestationErrorBody]
] = _CancelContractualInvestmentAttestationError()
