from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.environment_model import EnvironmentModelOrStr


class ProcurementPortalSupplier(SdkBaseModel):
    supplier_identifier: str = Field(alias="SupplierIdentifier")
    """The unique identifier of the supplier within the procurement portal."""

    seller_of_record: Optional[str] = Field(default=UNSET, alias="SellerOfRecord")
    """The Amazon Web Services seller of record associated with the supplier—the Amazon Web Services legal entity that
    issues invoices for the account (for example, AWS_INC or AWS_EUROPE)."""

    country_code: Optional[str] = Field(default=UNSET, alias="CountryCode")
    """The two-letter ISO 3166-1 alpha-2 country code associated with the supplier."""

    environment: Optional[EnvironmentModelOrStr] = Field(default=UNSET, alias="Environment")
    """The environment identifier for the supplier in the procurement portal. PROD for production env, or TEST for
    sandbox/test env."""


class ProcurementPortalSupplierDict(TypedDict):
    supplier_identifier: str
    seller_of_record: NotRequired[str]
    country_code: NotRequired[str]
    environment: NotRequired[EnvironmentModelOrStr]
