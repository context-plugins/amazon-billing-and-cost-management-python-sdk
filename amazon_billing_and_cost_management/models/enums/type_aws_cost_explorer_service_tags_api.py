from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class TypeAwsCostExplorerServiceTagsApi(str, Enum):
    """The type of cost allocation tag. You can use AWSGenerated or UserDefined type tags. AWSGenerated type tags are
    tags that Amazon Web Services defines and applies to support Amazon Web Services resources for cost allocation
    purposes. UserDefined type tags are tags that you define, create, and apply to resources."""

    AWS_GENERATED = "AWSGenerated"
    USER_DEFINED = "UserDefined"

    __str__ = str.__str__


TypeAwsCostExplorerServiceTagsApiOrStr: TypeAlias = Annotated[
    TypeAwsCostExplorerServiceTagsApi | str, open_enum_validator(TypeAwsCostExplorerServiceTagsApi)
]
