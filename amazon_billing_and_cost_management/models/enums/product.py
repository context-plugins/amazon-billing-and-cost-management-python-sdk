from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class Product(str, Enum):
    EC2 = "EC2"
    FARGATE = "Fargate"
    LAMBDA = "Lambda"
    SAGE_MAKER = "SageMaker"
    RDS = "RDS"
    DSQL = "DSQL"
    DYNAMO_DB = "DynamoDB"
    ELASTI_CACHE = "ElastiCache"
    DOC_DB = "DocDB"
    NEPTUNE = "Neptune"
    TIMESTREAM = "Timestream"
    KEYSPACES = "Keyspaces"
    DMS = "DMS"
    OPEN_SEARCH = "OpenSearch"

    __str__ = str.__str__


ProductOrStr: TypeAlias = Annotated[Product | str, open_enum_validator(Product)]
