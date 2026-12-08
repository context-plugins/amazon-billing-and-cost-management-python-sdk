from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetAwsCostExplorerServiceProcurementPortalPreferenceApi(str, Enum):
    INVOICING_CREATE_PROCUREMENT_PORTAL_PREFERENCE = "Invoicing.CreateProcurementPortalPreference"

    __str__ = str.__str__


XAmzTargetAwsCostExplorerServiceProcurementPortalPreferenceApiOrStr: TypeAlias = Annotated[
    XAmzTargetAwsCostExplorerServiceProcurementPortalPreferenceApi | str,
    open_enum_validator(XAmzTargetAwsCostExplorerServiceProcurementPortalPreferenceApi),
]
