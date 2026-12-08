from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetAwsCostExplorerServiceSourceViewApi(str, Enum):
    AWS_BILLING_ASSOCIATE_SOURCE_VIEWS = "AWSBilling.AssociateSourceViews"

    __str__ = str.__str__


XAmzTargetAwsCostExplorerServiceSourceViewApiOrStr: TypeAlias = Annotated[
    XAmzTargetAwsCostExplorerServiceSourceViewApi | str,
    open_enum_validator(XAmzTargetAwsCostExplorerServiceSourceViewApi),
]
