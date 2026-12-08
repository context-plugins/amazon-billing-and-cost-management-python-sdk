from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError, decode_json
from ..models.billingconductor_access_denied_exception import BillingconductorAccessDeniedException
from ..models.billingconductor_internal_server_exception import BillingconductorInternalServerException
from ..models.billingconductor_resource_not_found_exception import BillingconductorResourceNotFoundException
from ..models.billingconductor_throttling_exception import BillingconductorThrottlingException
from ..models.billingconductor_validation_exception import BillingconductorValidationException

ListPricingRulesAssociatedToPricingPlanErrorBody: TypeAlias = (
    BillingconductorValidationException
    | BillingconductorAccessDeniedException
    | BillingconductorResourceNotFoundException
    | BillingconductorThrottlingException
    | BillingconductorInternalServerException
    | RawError
)


@dataclass(frozen=True, slots=True)
class _ListPricingRulesAssociatedToPricingPlanError:
    def map(self, status_code: int, content: bytes) -> ListPricingRulesAssociatedToPricingPlanErrorBody:
        match status_code:
            case 400:
                return decode_json[BillingconductorValidationException](content)
            case 403:
                return decode_json[BillingconductorAccessDeniedException](content)
            case 404:
                return decode_json[BillingconductorResourceNotFoundException](content)
            case 429:
                return decode_json[BillingconductorThrottlingException](content)
            case 500:
                return decode_json[BillingconductorInternalServerException](content)
            case _:
                return RawError(status_code, content)


list_pricing_rules_associated_to_pricing_plan_error_mapper: Final[
    ErrorMapper[ListPricingRulesAssociatedToPricingPlanErrorBody]
] = _ListPricingRulesAssociatedToPricingPlanError()
