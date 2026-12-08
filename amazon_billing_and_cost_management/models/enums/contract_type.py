from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class ContractType(str, Enum):
    """The classification of the contract. Valid values are Cross-Service, Service-Specific, and Other. Cross-Service
    applies across multiple Amazon Web Services services. Service-Specific applies to a specific Amazon Web Services
    service. Other applies to other arrangements."""

    CROSS_SERVICE = "Cross-Service"
    SERVICE_SPECIFIC = "Service-Specific"
    OTHER = "Other"

    __str__ = str.__str__


ContractTypeOrStr: TypeAlias = Annotated[ContractType | str, open_enum_validator(ContractType)]
