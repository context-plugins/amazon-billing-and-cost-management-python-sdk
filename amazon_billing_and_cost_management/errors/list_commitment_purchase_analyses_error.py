from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

ListCommitmentPurchaseAnalysesErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _ListCommitmentPurchaseAnalysesError:
    def map(self, status_code: int, content: bytes) -> ListCommitmentPurchaseAnalysesErrorBody:
        match status_code:
            case 400:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


list_commitment_purchase_analyses_error_mapper: Final[
    ErrorMapper[ListCommitmentPurchaseAnalysesErrorBody]
] = _ListCommitmentPurchaseAnalysesError()
