from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class NameSavingsPlanFilter(str, Enum):
    """The filter name."""

    REGION = "region"
    EC2_INSTANCE_FAMILY = "ec2-instance-family"
    COMMITMENT = "commitment"
    UPFRONT = "upfront"
    TERM = "term"
    SAVINGS_PLAN_TYPE = "savings-plan-type"
    PAYMENT_OPTION = "payment-option"
    START = "start"
    END = "end"
    INSTANCE_FAMILY = "instance-family"

    __str__ = str.__str__


NameSavingsPlanFilterOrStr: TypeAlias = Annotated[
    NameSavingsPlanFilter | str, open_enum_validator(NameSavingsPlanFilter)
]
