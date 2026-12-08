from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetGetProcurementPortalPreference(str, Enum):
    INVOICING_GET_PROCUREMENT_PORTAL_PREFERENCE = "Invoicing.GetProcurementPortalPreference"

    __str__ = str.__str__


XAmzTargetGetProcurementPortalPreferenceOrStr: TypeAlias = Annotated[
    XAmzTargetGetProcurementPortalPreference | str, open_enum_validator(XAmzTargetGetProcurementPortalPreference)
]
