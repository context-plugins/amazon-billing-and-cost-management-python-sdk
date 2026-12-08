from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .invoice_configuration import InvoiceConfiguration, InvoiceConfigurationDict


class FeatureConfigurations(SdkBaseModel):
    invoice_configuration: Optional[InvoiceConfiguration] = Field(default=UNSET, alias="InvoiceConfiguration")


class FeatureConfigurationsDict(TypedDict):
    invoice_configuration: NotRequired[InvoiceConfigurationDict]
