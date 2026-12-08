from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class LegalEntity(SdkBaseModel):
    legal_entity_name: str = Field(alias="legalEntityName")
    """The name of the legal entity as it appears on the contract document. This value can be up to 256 characters."""


class LegalEntityDict(TypedDict):
    legal_entity_name: str
