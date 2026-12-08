from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .ec2_instance_details import Ec2InstanceDetails, Ec2InstanceDetailsDict
from .elasti_cache_instance_details import ElastiCacheInstanceDetails, ElastiCacheInstanceDetailsDict
from .es_instance_details import EsInstanceDetails, EsInstanceDetailsDict
from .memory_db_instance_details import MemoryDbInstanceDetails, MemoryDbInstanceDetailsDict
from .rds_instance_details import RdsInstanceDetails, RdsInstanceDetailsDict
from .redshift_instance_details import RedshiftInstanceDetails, RedshiftInstanceDetailsDict


class InstanceDetails(SdkBaseModel):
    ec2_instance_details: Optional[Ec2InstanceDetails] = Field(default=UNSET, alias="EC2InstanceDetails")
    rds_instance_details: Optional[RdsInstanceDetails] = Field(default=UNSET, alias="RDSInstanceDetails")
    redshift_instance_details: Optional[RedshiftInstanceDetails] = Field(default=UNSET, alias="RedshiftInstanceDetails")
    elasti_cache_instance_details: Optional[ElastiCacheInstanceDetails] = Field(
        default=UNSET, alias="ElastiCacheInstanceDetails"
    )
    es_instance_details: Optional[EsInstanceDetails] = Field(default=UNSET, alias="ESInstanceDetails")
    memory_db_instance_details: Optional[MemoryDbInstanceDetails] = Field(
        default=UNSET, alias="MemoryDBInstanceDetails"
    )


class InstanceDetailsDict(TypedDict):
    ec2_instance_details: NotRequired[Ec2InstanceDetailsDict]
    rds_instance_details: NotRequired[RdsInstanceDetailsDict]
    redshift_instance_details: NotRequired[RedshiftInstanceDetailsDict]
    elasti_cache_instance_details: NotRequired[ElastiCacheInstanceDetailsDict]
    es_instance_details: NotRequired[EsInstanceDetailsDict]
    memory_db_instance_details: NotRequired[MemoryDbInstanceDetailsDict]
