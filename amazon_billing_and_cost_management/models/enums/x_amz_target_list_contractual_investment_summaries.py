from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetListContractualInvestmentSummaries(str, Enum):
    AWS_BILLING_LIST_CONTRACTUAL_INVESTMENT_SUMMARIES = "AWSBilling.ListContractualInvestmentSummaries"

    __str__ = str.__str__


XAmzTargetListContractualInvestmentSummariesOrStr: TypeAlias = Annotated[
    XAmzTargetListContractualInvestmentSummaries | str,
    open_enum_validator(XAmzTargetListContractualInvestmentSummaries),
]
