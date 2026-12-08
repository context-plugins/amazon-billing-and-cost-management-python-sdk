from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetSendProcurementPortalValidation(str, Enum):
    INVOICING_SEND_PROCUREMENT_PORTAL_VALIDATION = "Invoicing.SendProcurementPortalValidation"

    __str__ = str.__str__


XAmzTargetSendProcurementPortalValidationOrStr: TypeAlias = Annotated[
    XAmzTargetSendProcurementPortalValidation | str, open_enum_validator(XAmzTargetSendProcurementPortalValidation)
]
