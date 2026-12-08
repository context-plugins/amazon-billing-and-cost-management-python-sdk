from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

GetCommitmentPurchaseAnalysisErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _GetCommitmentPurchaseAnalysisError:
    def map(self, status_code: int, content: bytes) -> GetCommitmentPurchaseAnalysisErrorBody:
        match status_code:
            case 400:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


get_commitment_purchase_analysis_error_mapper: Final[
    ErrorMapper[GetCommitmentPurchaseAnalysisErrorBody]
] = _GetCommitmentPurchaseAnalysisError()
