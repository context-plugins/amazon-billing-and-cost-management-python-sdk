from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetUpdateProcurementPortalPreferenceStatus(str, Enum):
    INVOICING_UPDATE_PROCUREMENT_PORTAL_PREFERENCE_STATUS = "Invoicing.UpdateProcurementPortalPreferenceStatus"

    __str__ = str.__str__


XAmzTargetUpdateProcurementPortalPreferenceStatusOrStr: TypeAlias = Annotated[
    XAmzTargetUpdateProcurementPortalPreferenceStatus | str,
    open_enum_validator(XAmzTargetUpdateProcurementPortalPreferenceStatus),
]
