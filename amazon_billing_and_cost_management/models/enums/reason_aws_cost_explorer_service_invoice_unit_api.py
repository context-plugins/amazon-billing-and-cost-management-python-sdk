from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class ReasonAwsCostExplorerServiceInvoiceUnitApi(str, Enum):
    """You don't have sufficient access to perform this action."""

    NON_MEMBER_PRESENT = "nonMemberPresent"
    MAX_ACCOUNTS_EXCEEDED = "maxAccountsExceeded"
    MAX_INVOICE_UNITS_EXCEEDED = "maxInvoiceUnitsExceeded"
    DUPLICATE_INVOICE_UNIT = "duplicateInvoiceUnit"
    MUTUAL_EXCLUSION_ERROR = "mutualExclusionError"
    ACCOUNT_MEMBERSHIP_ERROR = "accountMembershipError"
    TAX_SETTINGS_ERROR = "taxSettingsError"
    EXPIRED_NEXT_TOKEN = "expiredNextToken"
    INVALID_NEXT_TOKEN = "invalidNextToken"
    INVALID_INPUT = "invalidInput"
    FIELD_VALIDATION_FAILED = "fieldValidationFailed"
    CANNOT_PARSE = "cannotParse"
    UNKNOWN_OPERATION = "unknownOperation"
    OTHER = "other"

    __str__ = str.__str__


ReasonAwsCostExplorerServiceInvoiceUnitApiOrStr: TypeAlias = Annotated[
    ReasonAwsCostExplorerServiceInvoiceUnitApi | str, open_enum_validator(ReasonAwsCostExplorerServiceInvoiceUnitApi)
]
