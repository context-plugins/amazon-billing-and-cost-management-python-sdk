from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.industries import IndustriesOrStr


class TurkeyAdditionalInfo(SdkBaseModel):
    tax_office: Optional[str] = Field(default=UNSET, alias="taxOffice")
    """The tax office where you're registered. You can enter this information as a string. The Tax Settings API will add
    this information to your invoice. This parameter is required for business-to-business (B2B) and
    business-to-government customers. It's not required for business-to-consumer (B2C) customers."""

    kep_email_id: Optional[str] = Field(default=UNSET, alias="kepEmailId")
    """The Registered Electronic Mail (REM) that is used to send notarized communication. This parameter is optional for
    business-to-business (B2B) and business-to-government (B2G) customers. It's not required for business-to-consumer
    (B2C) customers."""

    secondary_tax_id: Optional[str] = Field(default=UNSET, alias="secondaryTaxId")
    """Secondary tax ID (“harcama birimi VKN”si”). If one isn't provided, we will use your VKN as the secondary ID."""

    industries: Optional[IndustriesOrStr] = UNSET
    """The industry information that tells the Tax Settings API if you're subject to additional withholding taxes. This
    information required for business-to-business (B2B) customers. This information is conditionally mandatory for B2B
    customers who are subject to KDV tax."""


class TurkeyAdditionalInfoDict(TypedDict):
    tax_office: NotRequired[str]
    kep_email_id: NotRequired[str]
    secondary_tax_id: NotRequired[str]
    industries: NotRequired[IndustriesOrStr]
