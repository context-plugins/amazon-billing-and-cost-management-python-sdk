from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class LanguageCodeListAccountActivitiesRequest(str, Enum):
    """The language code used to return translated titles."""

    EN_US = "en-US"
    EN_GB = "en-GB"
    ID_ID = "id-ID"
    DE_DE = "de-DE"
    ES_ES = "es-ES"
    FR_FR = "fr-FR"
    JA_JP = "ja-JP"
    IT_IT = "it-IT"
    PT_PT = "pt-PT"
    KO_KR = "ko-KR"
    ZH_CN = "zh-CN"
    ZH_TW = "zh-TW"
    TR_TR = "tr-TR"

    __str__ = str.__str__


LanguageCodeListAccountActivitiesRequestOrStr: TypeAlias = Annotated[
    LanguageCodeListAccountActivitiesRequest | str, open_enum_validator(LanguageCodeListAccountActivitiesRequest)
]
