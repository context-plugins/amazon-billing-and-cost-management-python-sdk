from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetGetBillingPreferences(str, Enum):
    AWS_BILLING_GET_BILLING_PREFERENCES = "AWSBilling.GetBillingPreferences"

    __str__ = str.__str__


XAmzTargetGetBillingPreferencesOrStr: TypeAlias = Annotated[
    XAmzTargetGetBillingPreferences | str, open_enum_validator(XAmzTargetGetBillingPreferences)
]
