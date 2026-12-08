from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .aurora_db_cluster_storage import AuroraDbClusterStorage, AuroraDbClusterStorageDict
from .compute_savings_plans import ComputeSavingsPlans, ComputeSavingsPlansDict
from .document_db_cluster import DocumentDbCluster, DocumentDbClusterDict
from .dynamo_db_reserved_capacity import DynamoDbReservedCapacity, DynamoDbReservedCapacityDict
from .dynamo_db_table import DynamoDbTable, DynamoDbTableDict
from .ebs_volume import EbsVolume, EbsVolumeDict
from .ec2_auto_scaling_group import Ec2AutoScalingGroup, Ec2AutoScalingGroupDict
from .ec2_instance import Ec2Instance, Ec2InstanceDict
from .ec2_instance_savings_plans import Ec2InstanceSavingsPlans, Ec2InstanceSavingsPlansDict
from .ec2_reserved_instances import Ec2ReservedInstances, Ec2ReservedInstancesDict
from .ecs_service import EcsService, EcsServiceDict
from .elasti_cache_cluster import ElastiCacheCluster, ElastiCacheClusterDict
from .elasti_cache_reserved_instances import ElastiCacheReservedInstances, ElastiCacheReservedInstancesDict
from .lambda_function import LambdaFunction, LambdaFunctionDict
from .memory_db_cluster import MemoryDbCluster, MemoryDbClusterDict
from .memory_db_reserved_instances import MemoryDbReservedInstances, MemoryDbReservedInstancesDict
from .nat_gateway import NatGateway, NatGatewayDict
from .open_search_reserved_instances import OpenSearchReservedInstances, OpenSearchReservedInstancesDict
from .rds_db_instance import RdsDbInstance, RdsDbInstanceDict
from .rds_db_instance_storage import RdsDbInstanceStorage, RdsDbInstanceStorageDict
from .rds_reserved_instances import RdsReservedInstances, RdsReservedInstancesDict
from .redshift_reserved_instances import RedshiftReservedInstances, RedshiftReservedInstancesDict
from .sage_maker_endpoint import SageMakerEndpoint, SageMakerEndpointDict
from .sage_maker_savings_plans import SageMakerSavingsPlans, SageMakerSavingsPlansDict
from .work_spaces import WorkSpaces, WorkSpacesDict


class CostOptimizationHubResourceDetails(SdkBaseModel):
    """Exactly one member is set."""

    lambda_function: Optional[LambdaFunction] = Field(default=UNSET, alias="lambdaFunction")
    ecs_service: Optional[EcsService] = Field(default=UNSET, alias="ecsService")
    ec2_instance: Optional[Ec2Instance] = Field(default=UNSET, alias="ec2Instance")
    ebs_volume: Optional[EbsVolume] = Field(default=UNSET, alias="ebsVolume")
    ec2_auto_scaling_group: Optional[Ec2AutoScalingGroup] = Field(default=UNSET, alias="ec2AutoScalingGroup")
    ec2_reserved_instances: Optional[Ec2ReservedInstances] = Field(default=UNSET, alias="ec2ReservedInstances")
    rds_reserved_instances: Optional[RdsReservedInstances] = Field(default=UNSET, alias="rdsReservedInstances")
    elasti_cache_reserved_instances: Optional[ElastiCacheReservedInstances] = Field(
        default=UNSET, alias="elastiCacheReservedInstances"
    )
    open_search_reserved_instances: Optional[OpenSearchReservedInstances] = Field(
        default=UNSET, alias="openSearchReservedInstances"
    )
    redshift_reserved_instances: Optional[RedshiftReservedInstances] = Field(
        default=UNSET, alias="redshiftReservedInstances"
    )
    ec2_instance_savings_plans: Optional[Ec2InstanceSavingsPlans] = Field(
        default=UNSET, alias="ec2InstanceSavingsPlans"
    )
    compute_savings_plans: Optional[ComputeSavingsPlans] = Field(default=UNSET, alias="computeSavingsPlans")
    sage_maker_savings_plans: Optional[SageMakerSavingsPlans] = Field(default=UNSET, alias="sageMakerSavingsPlans")
    rds_db_instance: Optional[RdsDbInstance] = Field(default=UNSET, alias="rdsDbInstance")
    rds_db_instance_storage: Optional[RdsDbInstanceStorage] = Field(default=UNSET, alias="rdsDbInstanceStorage")
    aurora_db_cluster_storage: Optional[AuroraDbClusterStorage] = Field(default=UNSET, alias="auroraDbClusterStorage")
    dynamo_db_reserved_capacity: Optional[DynamoDbReservedCapacity] = Field(
        default=UNSET, alias="dynamoDbReservedCapacity"
    )
    memory_db_reserved_instances: Optional[MemoryDbReservedInstances] = Field(
        default=UNSET, alias="memoryDbReservedInstances"
    )
    nat_gateway: Optional[NatGateway] = Field(default=UNSET, alias="natGateway")
    dynamo_db_table: Optional[DynamoDbTable] = Field(default=UNSET, alias="dynamoDbTable")
    elasti_cache_cluster: Optional[ElastiCacheCluster] = Field(default=UNSET, alias="elastiCacheCluster")
    memory_db_cluster: Optional[MemoryDbCluster] = Field(default=UNSET, alias="memoryDbCluster")
    document_db_cluster: Optional[DocumentDbCluster] = Field(default=UNSET, alias="documentDbCluster")
    work_spaces: Optional[WorkSpaces] = Field(default=UNSET, alias="workSpaces")
    sage_maker_endpoint: Optional[SageMakerEndpoint] = Field(default=UNSET, alias="sageMakerEndpoint")


class CostOptimizationHubResourceDetailsDict(TypedDict):
    lambda_function: NotRequired[LambdaFunctionDict]
    ecs_service: NotRequired[EcsServiceDict]
    ec2_instance: NotRequired[Ec2InstanceDict]
    ebs_volume: NotRequired[EbsVolumeDict]
    ec2_auto_scaling_group: NotRequired[Ec2AutoScalingGroupDict]
    ec2_reserved_instances: NotRequired[Ec2ReservedInstancesDict]
    rds_reserved_instances: NotRequired[RdsReservedInstancesDict]
    elasti_cache_reserved_instances: NotRequired[ElastiCacheReservedInstancesDict]
    open_search_reserved_instances: NotRequired[OpenSearchReservedInstancesDict]
    redshift_reserved_instances: NotRequired[RedshiftReservedInstancesDict]
    ec2_instance_savings_plans: NotRequired[Ec2InstanceSavingsPlansDict]
    compute_savings_plans: NotRequired[ComputeSavingsPlansDict]
    sage_maker_savings_plans: NotRequired[SageMakerSavingsPlansDict]
    rds_db_instance: NotRequired[RdsDbInstanceDict]
    rds_db_instance_storage: NotRequired[RdsDbInstanceStorageDict]
    aurora_db_cluster_storage: NotRequired[AuroraDbClusterStorageDict]
    dynamo_db_reserved_capacity: NotRequired[DynamoDbReservedCapacityDict]
    memory_db_reserved_instances: NotRequired[MemoryDbReservedInstancesDict]
    nat_gateway: NotRequired[NatGatewayDict]
    dynamo_db_table: NotRequired[DynamoDbTableDict]
    elasti_cache_cluster: NotRequired[ElastiCacheClusterDict]
    memory_db_cluster: NotRequired[MemoryDbClusterDict]
    document_db_cluster: NotRequired[DocumentDbClusterDict]
    work_spaces: NotRequired[WorkSpacesDict]
    sage_maker_endpoint: NotRequired[SageMakerEndpointDict]
