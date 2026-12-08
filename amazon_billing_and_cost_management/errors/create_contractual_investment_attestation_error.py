from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

CreateContractualInvestmentAttestationErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _CreateContractualInvestmentAttestationError:
    def map(self, status_code: int, content: bytes) -> CreateContractualInvestmentAttestationErrorBody:
        match status_code:
            case 400 | 403 | 404 | 409 | 429 | 500:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


create_contractual_investment_attestation_error_mapper: Final[
    ErrorMapper[CreateContractualInvestmentAttestationErrorBody]
] = _CreateContractualInvestmentAttestationError()
