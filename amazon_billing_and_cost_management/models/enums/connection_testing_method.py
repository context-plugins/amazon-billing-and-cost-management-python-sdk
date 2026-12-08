from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class ConnectionTestingMethod(str, Enum):
    """The method to use for testing the connection to the procurement portal."""

    PROD_ENV_DOLLAR_TEST = "PROD_ENV_DOLLAR_TEST"
    TEST_ENV_REPLAY_TEST = "TEST_ENV_REPLAY_TEST"

    __str__ = str.__str__


ConnectionTestingMethodOrStr: TypeAlias = Annotated[
    ConnectionTestingMethod | str, open_enum_validator(ConnectionTestingMethod)
]
