from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class Industries(str, Enum):
    """The industry information that tells the Tax Settings API if you're subject to additional withholding taxes. This
    information required for business-to-business (B2B) customers. This information is conditionally mandatory for B2B
    customers who are subject to KDV tax."""

    CIRCULATING_ORG = "CirculatingOrg"
    PROFESSIONAL_ORG = "ProfessionalOrg"
    BANKS = "Banks"
    INSURANCE = "Insurance"
    PENSION_AND_BENEFIT_FUNDS = "PensionAndBenefitFunds"
    DEVELOPMENT_AGENCIES = "DevelopmentAgencies"

    __str__ = str.__str__


IndustriesOrStr: TypeAlias = Annotated[Industries | str, open_enum_validator(Industries)]
