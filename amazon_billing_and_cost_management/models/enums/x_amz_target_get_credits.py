from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetGetCredits(str, Enum):
    AWS_BILLING_GET_CREDITS = "AWSBilling.GetCredits"

    __str__ = str.__str__


XAmzTargetGetCreditsOrStr: TypeAlias = Annotated[XAmzTargetGetCredits | str, open_enum_validator(XAmzTargetGetCredits)]
