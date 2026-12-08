from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetRedeemCredits(str, Enum):
    AWS_BILLING_REDEEM_CREDITS = "AWSBilling.RedeemCredits"

    __str__ = str.__str__


XAmzTargetRedeemCreditsOrStr: TypeAlias = Annotated[
    XAmzTargetRedeemCredits | str, open_enum_validator(XAmzTargetRedeemCredits)
]
