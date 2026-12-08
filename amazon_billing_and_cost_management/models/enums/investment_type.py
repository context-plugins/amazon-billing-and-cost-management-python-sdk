from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class InvestmentType(str, Enum):
    """The type of the investment summary. Valid values are MILESTONE_BASED and OUTCOME_BASED. OUTCOME_BASED investments
    can be attested to, upon completion of outcomes. MILESTONE_BASED are automatically triggered by Amazon Web Services,
    based on the time schedule in the contract."""

    MILESTONE_BASED = "MILESTONE_BASED"
    OUTCOME_BASED = "OUTCOME_BASED"

    __str__ = str.__str__


InvestmentTypeOrStr: TypeAlias = Annotated[InvestmentType | str, open_enum_validator(InvestmentType)]
