from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class BillingEntity(str, Enum):
    """Helps you identify whether your invoices are for Amazon Web Services Marketplace or for purchases of other Amazon
    Web Services services."""

    AWS = "AWS"
    AWS_MARKETPLACE = "AWS_MARKETPLACE"

    __str__ = str.__str__


BillingEntityOrStr: TypeAlias = Annotated[BillingEntity | str, open_enum_validator(BillingEntity)]
