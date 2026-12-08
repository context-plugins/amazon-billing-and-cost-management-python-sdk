from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class KeyAwsCostExplorerServiceDashboardApi(str, Enum):
    """The key of the dimension to filter on (for example, SERVICE, USAGE_TYPE, or OPERATION)."""

    AZ = "AZ"
    INSTANCE_TYPE = "INSTANCE_TYPE"
    LINKED_ACCOUNT = "LINKED_ACCOUNT"
    OPERATION = "OPERATION"
    PURCHASE_TYPE = "PURCHASE_TYPE"
    REGION = "REGION"
    SERVICE = "SERVICE"
    USAGE_TYPE = "USAGE_TYPE"
    USAGE_TYPE_GROUP = "USAGE_TYPE_GROUP"
    RECORD_TYPE = "RECORD_TYPE"
    RESOURCE_ID = "RESOURCE_ID"
    SUBSCRIPTION_ID = "SUBSCRIPTION_ID"
    TAG_KEY = "TAG_KEY"
    OPERATING_SYSTEM = "OPERATING_SYSTEM"
    TENANCY = "TENANCY"
    BILLING_ENTITY = "BILLING_ENTITY"
    RESERVATION_ID = "RESERVATION_ID"
    COST_CATEGORY_NAME = "COST_CATEGORY_NAME"
    DATABASE_ENGINE = "DATABASE_ENGINE"
    LEGAL_ENTITY_NAME = "LEGAL_ENTITY_NAME"
    SAVINGS_PLANS_TYPE = "SAVINGS_PLANS_TYPE"
    INSTANCE_TYPE_FAMILY = "INSTANCE_TYPE_FAMILY"
    CACHE_ENGINE = "CACHE_ENGINE"
    DEPLOYMENT_OPTION = "DEPLOYMENT_OPTION"
    SCOPE = "SCOPE"
    PLATFORM = "PLATFORM"

    __str__ = str.__str__


KeyAwsCostExplorerServiceDashboardApiOrStr: TypeAlias = Annotated[
    KeyAwsCostExplorerServiceDashboardApi | str, open_enum_validator(KeyAwsCostExplorerServiceDashboardApi)
]
