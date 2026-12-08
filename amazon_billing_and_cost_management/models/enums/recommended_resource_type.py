from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class RecommendedResourceType(str, Enum):
    """The resource type of the recommendation."""

    EC2_INSTANCE = "Ec2Instance"
    LAMBDA_FUNCTION = "LambdaFunction"
    EBS_VOLUME = "EbsVolume"
    ECS_SERVICE = "EcsService"
    EC2_AUTO_SCALING_GROUP = "Ec2AutoScalingGroup"
    EC2_INSTANCE_SAVINGS_PLANS = "Ec2InstanceSavingsPlans"
    COMPUTE_SAVINGS_PLANS = "ComputeSavingsPlans"
    SAGE_MAKER_SAVINGS_PLANS = "SageMakerSavingsPlans"
    EC2_RESERVED_INSTANCES = "Ec2ReservedInstances"
    RDS_RESERVED_INSTANCES = "RdsReservedInstances"
    OPEN_SEARCH_RESERVED_INSTANCES = "OpenSearchReservedInstances"
    REDSHIFT_RESERVED_INSTANCES = "RedshiftReservedInstances"
    ELASTI_CACHE_RESERVED_INSTANCES = "ElastiCacheReservedInstances"
    RDS_DB_INSTANCE_STORAGE = "RdsDbInstanceStorage"
    RDS_DB_INSTANCE = "RdsDbInstance"
    AURORA_DB_CLUSTER_STORAGE = "AuroraDbClusterStorage"
    DYNAMO_DB_RESERVED_CAPACITY = "DynamoDbReservedCapacity"
    MEMORY_DB_RESERVED_INSTANCES = "MemoryDbReservedInstances"
    NAT_GATEWAY = "NatGateway"
    DYNAMO_DB_TABLE = "DynamoDBTable"
    ELASTI_CACHE_CLUSTER = "ElastiCacheCluster"
    MEMORY_DB_CLUSTER = "MemoryDBCluster"
    DOCUMENT_DB_CLUSTER = "DocumentDBCluster"
    WORK_SPACES = "WorkSpaces"
    SAGE_MAKER_ENDPOINT = "SageMakerEndpoint"

    __str__ = str.__str__


RecommendedResourceTypeOrStr: TypeAlias = Annotated[
    RecommendedResourceType | str, open_enum_validator(RecommendedResourceType)
]
