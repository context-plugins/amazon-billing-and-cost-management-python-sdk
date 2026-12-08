from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class ServiceCodeDescribeSavingsPlansOfferingRatesRequest(str, Enum):
    AMAZON_EC2 = "AmazonEC2"
    AMAZON_ECS = "AmazonECS"
    AMAZON_EKS = "AmazonEKS"
    AWS_LAMBDA = "AWSLambda"
    AMAZON_SAGE_MAKER = "AmazonSageMaker"
    AMAZON_RDS = "AmazonRDS"
    AURORA_DSQL = "AuroraDSQL"
    AMAZON_DYNAMO_DB = "AmazonDynamoDB"
    AMAZON_ELASTI_CACHE = "AmazonElastiCache"
    AMAZON_DOC_DB = "AmazonDocDB"
    AMAZON_NEPTUNE = "AmazonNeptune"
    AMAZON_TIMESTREAM = "AmazonTimestream"
    AMAZON_MCS = "AmazonMCS"
    AWS_DATABASE_MIGRATION_SVC = "AWSDatabaseMigrationSvc"
    AMAZON_ES = "AmazonES"

    __str__ = str.__str__


ServiceCodeDescribeSavingsPlansOfferingRatesRequestOrStr: TypeAlias = Annotated[
    ServiceCodeDescribeSavingsPlansOfferingRatesRequest | str,
    open_enum_validator(ServiceCodeDescribeSavingsPlansOfferingRatesRequest),
]
