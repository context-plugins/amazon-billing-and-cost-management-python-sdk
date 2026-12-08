from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetAwsCostExplorerServiceContractApi(str, Enum):
    AWS_BILLING_ASSOCIATE_CONTRACT = "AWSBilling.AssociateContract"

    __str__ = str.__str__


XAmzTargetAwsCostExplorerServiceContractApiOrStr: TypeAlias = Annotated[
    XAmzTargetAwsCostExplorerServiceContractApi | str, open_enum_validator(XAmzTargetAwsCostExplorerServiceContractApi)
]
