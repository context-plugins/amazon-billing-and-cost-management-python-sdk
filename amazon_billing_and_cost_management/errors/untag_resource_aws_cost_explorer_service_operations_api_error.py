from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

UntagResourceAwsCostExplorerServiceOperationsApiErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _UntagResourceAwsCostExplorerServiceOperationsApiError:
    def map(self, status_code: int, content: bytes) -> UntagResourceAwsCostExplorerServiceOperationsApiErrorBody:
        match status_code:
            case 400 | 404:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


untag_resource_aws_cost_explorer_service_operations_api_error_mapper: Final[
    ErrorMapper[UntagResourceAwsCostExplorerServiceOperationsApiErrorBody]
] = _UntagResourceAwsCostExplorerServiceOperationsApiError()
