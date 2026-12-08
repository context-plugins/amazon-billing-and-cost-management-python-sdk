from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetUpdateBillingPreferences(str, Enum):
    AWS_BILLING_UPDATE_BILLING_PREFERENCES = "AWSBilling.UpdateBillingPreferences"

    __str__ = str.__str__


XAmzTargetUpdateBillingPreferencesOrStr: TypeAlias = Annotated[
    XAmzTargetUpdateBillingPreferences | str, open_enum_validator(XAmzTargetUpdateBillingPreferences)
]
