from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetVerifyProcurementPortalValidation(str, Enum):
    INVOICING_VERIFY_PROCUREMENT_PORTAL_VALIDATION = "Invoicing.VerifyProcurementPortalValidation"

    __str__ = str.__str__


XAmzTargetVerifyProcurementPortalValidationOrStr: TypeAlias = Annotated[
    XAmzTargetVerifyProcurementPortalValidation | str, open_enum_validator(XAmzTargetVerifyProcurementPortalValidation)
]
