from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class DealerType(str, Enum):
    """Dealer type for your TRN in Israel. If you're not a local authorized dealer with an Israeli VAT ID, specify your
    tax identification number so that Amazon Web Services can send you a compliant tax invoice."""

    AUTHORIZED = "Authorized"
    NON_AUTHORIZED = "Non-authorized"

    __str__ = str.__str__


DealerTypeOrStr: TypeAlias = Annotated[DealerType | str, open_enum_validator(DealerType)]
