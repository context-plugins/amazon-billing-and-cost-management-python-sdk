from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetDisassociateSourceViews(str, Enum):
    AWS_BILLING_DISASSOCIATE_SOURCE_VIEWS = "AWSBilling.DisassociateSourceViews"

    __str__ = str.__str__


XAmzTargetDisassociateSourceViewsOrStr: TypeAlias = Annotated[
    XAmzTargetDisassociateSourceViews | str, open_enum_validator(XAmzTargetDisassociateSourceViews)
]
