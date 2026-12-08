from __future__ import annotations

from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .batch_delete_tax_registration_error import BatchDeleteTaxRegistrationError, BatchDeleteTaxRegistrationErrorDict


class BatchDeleteTaxRegistrationResponse(SdkBaseModel):
    errors: list[BatchDeleteTaxRegistrationError]
    """The list of errors for the accounts the TRN information could not be deleted for."""


class BatchDeleteTaxRegistrationResponseDict(TypedDict):
    errors: list[BatchDeleteTaxRegistrationErrorDict]
