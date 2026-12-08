from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class AddressType(str, Enum):
    """The type of address associated with the legal profile."""

    TAX_ADDRESS = "TaxAddress"
    BILLING_ADDRESS = "BillingAddress"
    CONTACT_ADDRESS = "ContactAddress"

    __str__ = str.__str__


AddressTypeOrStr: TypeAlias = Annotated[AddressType | str, open_enum_validator(AddressType)]
