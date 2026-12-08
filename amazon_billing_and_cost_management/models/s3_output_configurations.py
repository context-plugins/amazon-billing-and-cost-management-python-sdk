from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .enums.compression import CompressionOrStr
from .enums.format import FormatOrStr
from .enums.output_type import OutputTypeOrStr
from .enums.overwrite import OverwriteOrStr


class S3OutputConfigurations(SdkBaseModel):
    output_type: OutputTypeOrStr = Field(alias="OutputType")
    """The output type for the data export."""

    format: FormatOrStr = Field(alias="Format")
    """The file format for the data export."""

    compression: CompressionOrStr = Field(alias="Compression")
    """The compression type for the data export."""

    overwrite: OverwriteOrStr = Field(alias="Overwrite")
    """The rule to follow when generating a version of the data export file. You have the choice to overwrite the
    previous version or to be delivered in addition to the previous versions. Overwriting exports can save on Amazon S3
    storage costs. Creating new export versions allows you to track the changes in cost and usage data over time."""


class S3OutputConfigurationsDict(TypedDict):
    output_type: OutputTypeOrStr
    format: FormatOrStr
    compression: CompressionOrStr
    overwrite: OverwriteOrStr
