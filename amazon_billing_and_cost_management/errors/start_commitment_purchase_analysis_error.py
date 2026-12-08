from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

StartCommitmentPurchaseAnalysisErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _StartCommitmentPurchaseAnalysisError:
    def map(self, status_code: int, content: bytes) -> StartCommitmentPurchaseAnalysisErrorBody:
        match status_code:
            case 400 | 402:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


start_commitment_purchase_analysis_error_mapper: Final[
    ErrorMapper[StartCommitmentPurchaseAnalysisErrorBody]
] = _StartCommitmentPurchaseAnalysisError()
