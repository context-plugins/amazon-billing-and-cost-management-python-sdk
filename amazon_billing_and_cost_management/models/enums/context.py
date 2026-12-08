from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class Context(str, Enum):
    """The context for the call to GetDimensionValues. This can be RESERVATIONS or COST_AND_USAGE. The default value is
    COST_AND_USAGE. If the context is set to RESERVATIONS, the resulting dimension values can be used in the
    GetReservationUtilization operation. If the context is set to COST_AND_USAGE, the resulting dimension values can be
    used in the GetCostAndUsage operation. If you set the context to COST_AND_USAGE, you can use the following
    dimensions for searching: AZ - The Availability Zone. An example is us-east-1a. BILLING_ENTITY - The Amazon Web
    Services seller that your account is with. Poss"""

    COST_AND_USAGE = "COST_AND_USAGE"
    RESERVATIONS = "RESERVATIONS"
    SAVINGS_PLANS = "SAVINGS_PLANS"

    __str__ = str.__str__


ContextOrStr: TypeAlias = Annotated[Context | str, open_enum_validator(Context)]
