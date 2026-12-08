from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .add_reserved_instance_action import AddReservedInstanceAction, AddReservedInstanceActionDict
from .add_savings_plan_action import AddSavingsPlanAction, AddSavingsPlanActionDict
from .negate_reserved_instance_action import NegateReservedInstanceAction, NegateReservedInstanceActionDict
from .negate_savings_plan_action import NegateSavingsPlanAction, NegateSavingsPlanActionDict


class BillScenarioCommitmentModificationAction(SdkBaseModel):
    """Exactly one member is set."""

    add_reserved_instance_action: Optional[AddReservedInstanceAction] = Field(
        default=UNSET, alias="addReservedInstanceAction"
    )
    add_savings_plan_action: Optional[AddSavingsPlanAction] = Field(default=UNSET, alias="addSavingsPlanAction")
    negate_reserved_instance_action: Optional[NegateReservedInstanceAction] = Field(
        default=UNSET, alias="negateReservedInstanceAction"
    )
    negate_savings_plan_action: Optional[NegateSavingsPlanAction] = Field(
        default=UNSET, alias="negateSavingsPlanAction"
    )


class BillScenarioCommitmentModificationActionDict(TypedDict):
    add_reserved_instance_action: NotRequired[AddReservedInstanceActionDict]
    add_savings_plan_action: NotRequired[AddSavingsPlanActionDict]
    negate_reserved_instance_action: NotRequired[NegateReservedInstanceActionDict]
    negate_savings_plan_action: NotRequired[NegateSavingsPlanActionDict]
