from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class ErrorCodeMalformedToken(str, Enum):
    """400"""

    MALFORMED_TOKEN = "MalformedToken"
    EXPIRED_TOKEN = "ExpiredToken"
    INVALID_TOKEN = "InvalidToken"
    FIELD_VALIDATION_FAILED = "FieldValidationFailed"
    MISSING_INPUT = "MissingInput"
    NON_INDIA_CUSTOMER_CAN_NOT_SET_PAN = "NonIndiaCustomerCanNotSetPAN"
    GST_EXISTENCE_BLOCK_SET_PAN = "GSTExistenceBlockSetPAN"

    __str__ = str.__str__


ErrorCodeMalformedTokenOrStr: TypeAlias = Annotated[
    ErrorCodeMalformedToken | str, open_enum_validator(ErrorCodeMalformedToken)
]
