from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class ResourceTypeInvoiceSummariesSelector(str, Enum):
    """The query identifier type (INVOICE_ID or ACCOUNT_ID)."""

    ACCOUNT_ID = "ACCOUNT_ID"
    INVOICE_ID = "INVOICE_ID"

    __str__ = str.__str__


ResourceTypeInvoiceSummariesSelectorOrStr: TypeAlias = Annotated[
    ResourceTypeInvoiceSummariesSelector | str, open_enum_validator(ResourceTypeInvoiceSummariesSelector)
]
