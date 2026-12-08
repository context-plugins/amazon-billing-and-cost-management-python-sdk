from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class Feature(str, Enum):
    """The feature this preference belongs to."""

    RI_SHARING = "RI_SHARING"
    RI_SHARING_HISTORY = "RI_SHARING_HISTORY"
    CREDIT_SHARING = "CREDIT_SHARING"
    CREDIT_SHARING_HISTORY = "CREDIT_SHARING_HISTORY"
    CREDIT_LEVEL_SHARING = "CREDIT_LEVEL_SHARING"
    BILLING_ALERTS = "BILLING_ALERTS"
    CREDIT_PREFERENCE_OPTIONS = "CREDIT_PREFERENCE_OPTIONS"

    __str__ = str.__str__


FeatureOrStr: TypeAlias = Annotated[Feature | str, open_enum_validator(Feature)]
