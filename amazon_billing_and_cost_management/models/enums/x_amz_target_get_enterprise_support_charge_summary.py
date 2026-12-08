from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetGetEnterpriseSupportChargeSummary(str, Enum):
    AWS_BILLING_GET_ENTERPRISE_SUPPORT_CHARGE_SUMMARY = "AWSBilling.GetEnterpriseSupportChargeSummary"

    __str__ = str.__str__


XAmzTargetGetEnterpriseSupportChargeSummaryOrStr: TypeAlias = Annotated[
    XAmzTargetGetEnterpriseSupportChargeSummary | str, open_enum_validator(XAmzTargetGetEnterpriseSupportChargeSummary)
]
