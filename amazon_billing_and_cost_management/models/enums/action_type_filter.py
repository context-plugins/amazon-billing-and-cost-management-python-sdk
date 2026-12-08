from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class ActionTypeFilter(str, Enum):
    RIGHTSIZE = "Rightsize"
    STOP = "Stop"
    UPGRADE = "Upgrade"
    PURCHASE_SAVINGS_PLANS = "PurchaseSavingsPlans"
    PURCHASE_RESERVED_INSTANCES = "PurchaseReservedInstances"
    MIGRATE_TO_GRAVITON = "MigrateToGraviton"
    DELETE = "Delete"
    SCALE_IN = "ScaleIn"

    __str__ = str.__str__


ActionTypeFilterOrStr: TypeAlias = Annotated[ActionTypeFilter | str, open_enum_validator(ActionTypeFilter)]
