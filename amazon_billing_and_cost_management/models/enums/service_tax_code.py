from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class ServiceTaxCode(str, Enum):
    CONSULTANCY = "Consultancy"
    DIGITAL_SERVICE_AND_ELECTRONIC_MEDIUM = "Digital Service And Electronic Medium"
    IT_SERVICES = "IT Services"
    TRAINING_OR_COACHING = "Training Or Coaching"

    __str__ = str.__str__


ServiceTaxCodeOrStr: TypeAlias = Annotated[ServiceTaxCode | str, open_enum_validator(ServiceTaxCode)]
