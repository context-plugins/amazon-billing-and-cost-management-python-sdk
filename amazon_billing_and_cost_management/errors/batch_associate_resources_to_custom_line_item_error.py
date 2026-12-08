from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError, decode_json
from ..models.billingconductor_access_denied_exception import BillingconductorAccessDeniedException
from ..models.billingconductor_conflict_exception import BillingconductorConflictException
from ..models.billingconductor_internal_server_exception import BillingconductorInternalServerException
from ..models.billingconductor_resource_not_found_exception import BillingconductorResourceNotFoundException
from ..models.billingconductor_throttling_exception import BillingconductorThrottlingException
from ..models.billingconductor_validation_exception import BillingconductorValidationException
from ..models.service_limit_exceeded_exception import ServiceLimitExceededException

BatchAssociateResourcesToCustomLineItemErrorBody: TypeAlias = (
    BillingconductorValidationException
    | ServiceLimitExceededException
    | BillingconductorAccessDeniedException
    | BillingconductorResourceNotFoundException
    | BillingconductorConflictException
    | BillingconductorThrottlingException
    | BillingconductorInternalServerException
    | RawError
)


@dataclass(frozen=True, slots=True)
class _BatchAssociateResourcesToCustomLineItemError:
    def map(self, status_code: int, content: bytes) -> BatchAssociateResourcesToCustomLineItemErrorBody:
        match status_code:
            case 400:
                return decode_json[BillingconductorValidationException](content)
            case 402:
                return decode_json[ServiceLimitExceededException](content)
            case 403:
                return decode_json[BillingconductorAccessDeniedException](content)
            case 404:
                return decode_json[BillingconductorResourceNotFoundException](content)
            case 409:
                return decode_json[BillingconductorConflictException](content)
            case 429:
                return decode_json[BillingconductorThrottlingException](content)
            case 500:
                return decode_json[BillingconductorInternalServerException](content)
            case _:
                return RawError(status_code, content)


batch_associate_resources_to_custom_line_item_error_mapper: Final[
    ErrorMapper[BatchAssociateResourcesToCustomLineItemErrorBody]
] = _BatchAssociateResourcesToCustomLineItemError()
