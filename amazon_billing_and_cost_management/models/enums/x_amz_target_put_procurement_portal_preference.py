from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetPutProcurementPortalPreference(str, Enum):
    INVOICING_PUT_PROCUREMENT_PORTAL_PREFERENCE = "Invoicing.PutProcurementPortalPreference"

    __str__ = str.__str__


XAmzTargetPutProcurementPortalPreferenceOrStr: TypeAlias = Annotated[
    XAmzTargetPutProcurementPortalPreference | str, open_enum_validator(XAmzTargetPutProcurementPortalPreference)
]
