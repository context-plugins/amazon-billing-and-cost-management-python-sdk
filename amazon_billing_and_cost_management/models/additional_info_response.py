from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .belgium_additional_info import BelgiumAdditionalInfo, BelgiumAdditionalInfoDict
from .brazil_additional_info import BrazilAdditionalInfo, BrazilAdditionalInfoDict
from .canada_additional_info import CanadaAdditionalInfo, CanadaAdditionalInfoDict
from .chile_additional_info import ChileAdditionalInfo, ChileAdditionalInfoDict
from .colombia_additional_info import ColombiaAdditionalInfo, ColombiaAdditionalInfoDict
from .egypt_additional_info import EgyptAdditionalInfo, EgyptAdditionalInfoDict
from .estonia_additional_info import EstoniaAdditionalInfo, EstoniaAdditionalInfoDict
from .france_additional_info import FranceAdditionalInfo, FranceAdditionalInfoDict
from .georgia_additional_info import GeorgiaAdditionalInfo, GeorgiaAdditionalInfoDict
from .germany_additional_info import GermanyAdditionalInfo, GermanyAdditionalInfoDict
from .greece_additional_info import GreeceAdditionalInfo, GreeceAdditionalInfoDict
from .india_additional_info import IndiaAdditionalInfo, IndiaAdditionalInfoDict
from .indonesia_additional_info import IndonesiaAdditionalInfo, IndonesiaAdditionalInfoDict
from .israel_additional_info import IsraelAdditionalInfo, IsraelAdditionalInfoDict
from .italy_additional_info import ItalyAdditionalInfo, ItalyAdditionalInfoDict
from .kenya_additional_info import KenyaAdditionalInfo, KenyaAdditionalInfoDict
from .malaysia_additional_info import MalaysiaAdditionalInfo, MalaysiaAdditionalInfoDict
from .mexico_additional_info import MexicoAdditionalInfo, MexicoAdditionalInfoDict
from .monaco_additional_info import MonacoAdditionalInfo, MonacoAdditionalInfoDict
from .philippines_additional_info import PhilippinesAdditionalInfo, PhilippinesAdditionalInfoDict
from .poland_additional_info import PolandAdditionalInfo, PolandAdditionalInfoDict
from .romania_additional_info import RomaniaAdditionalInfo, RomaniaAdditionalInfoDict
from .saudi_arabia_additional_info import SaudiArabiaAdditionalInfo, SaudiArabiaAdditionalInfoDict
from .south_korea_additional_info import SouthKoreaAdditionalInfo, SouthKoreaAdditionalInfoDict
from .spain_additional_info import SpainAdditionalInfo, SpainAdditionalInfoDict
from .turkey_additional_info import TurkeyAdditionalInfo, TurkeyAdditionalInfoDict
from .ukraine_additional_info import UkraineAdditionalInfo, UkraineAdditionalInfoDict
from .uzbekistan_additional_info import UzbekistanAdditionalInfo, UzbekistanAdditionalInfoDict
from .vietnam_additional_info import VietnamAdditionalInfo, VietnamAdditionalInfoDict


class AdditionalInfoResponse(SdkBaseModel):
    malaysia_additional_info: Optional[MalaysiaAdditionalInfo] = Field(default=UNSET, alias="malaysiaAdditionalInfo")
    israel_additional_info: Optional[IsraelAdditionalInfo] = Field(default=UNSET, alias="israelAdditionalInfo")
    estonia_additional_info: Optional[EstoniaAdditionalInfo] = Field(default=UNSET, alias="estoniaAdditionalInfo")
    canada_additional_info: Optional[CanadaAdditionalInfo] = Field(default=UNSET, alias="canadaAdditionalInfo")
    brazil_additional_info: Optional[BrazilAdditionalInfo] = Field(default=UNSET, alias="brazilAdditionalInfo")
    spain_additional_info: Optional[SpainAdditionalInfo] = Field(default=UNSET, alias="spainAdditionalInfo")
    kenya_additional_info: Optional[KenyaAdditionalInfo] = Field(default=UNSET, alias="kenyaAdditionalInfo")
    south_korea_additional_info: Optional[SouthKoreaAdditionalInfo] = Field(
        default=UNSET, alias="southKoreaAdditionalInfo"
    )
    turkey_additional_info: Optional[TurkeyAdditionalInfo] = Field(default=UNSET, alias="turkeyAdditionalInfo")
    georgia_additional_info: Optional[GeorgiaAdditionalInfo] = Field(default=UNSET, alias="georgiaAdditionalInfo")
    italy_additional_info: Optional[ItalyAdditionalInfo] = Field(default=UNSET, alias="italyAdditionalInfo")
    romania_additional_info: Optional[RomaniaAdditionalInfo] = Field(default=UNSET, alias="romaniaAdditionalInfo")
    ukraine_additional_info: Optional[UkraineAdditionalInfo] = Field(default=UNSET, alias="ukraineAdditionalInfo")
    poland_additional_info: Optional[PolandAdditionalInfo] = Field(default=UNSET, alias="polandAdditionalInfo")
    saudi_arabia_additional_info: Optional[SaudiArabiaAdditionalInfo] = Field(
        default=UNSET, alias="saudiArabiaAdditionalInfo"
    )
    india_additional_info: Optional[IndiaAdditionalInfo] = Field(default=UNSET, alias="indiaAdditionalInfo")
    indonesia_additional_info: Optional[IndonesiaAdditionalInfo] = Field(default=UNSET, alias="indonesiaAdditionalInfo")
    vietnam_additional_info: Optional[VietnamAdditionalInfo] = Field(default=UNSET, alias="vietnamAdditionalInfo")
    egypt_additional_info: Optional[EgyptAdditionalInfo] = Field(default=UNSET, alias="egyptAdditionalInfo")
    greece_additional_info: Optional[GreeceAdditionalInfo] = Field(default=UNSET, alias="greeceAdditionalInfo")
    uzbekistan_additional_info: Optional[UzbekistanAdditionalInfo] = Field(
        default=UNSET, alias="uzbekistanAdditionalInfo"
    )
    philippines_additional_info: Optional[PhilippinesAdditionalInfo] = Field(
        default=UNSET, alias="philippinesAdditionalInfo"
    )
    belgium_additional_info: Optional[BelgiumAdditionalInfo] = Field(default=UNSET, alias="belgiumAdditionalInfo")
    chile_additional_info: Optional[ChileAdditionalInfo] = Field(default=UNSET, alias="chileAdditionalInfo")
    france_additional_info: Optional[FranceAdditionalInfo] = Field(default=UNSET, alias="franceAdditionalInfo")
    monaco_additional_info: Optional[MonacoAdditionalInfo] = Field(default=UNSET, alias="monacoAdditionalInfo")
    germany_additional_info: Optional[GermanyAdditionalInfo] = Field(default=UNSET, alias="germanyAdditionalInfo")
    mexico_additional_info: Optional[MexicoAdditionalInfo] = Field(default=UNSET, alias="mexicoAdditionalInfo")
    colombia_additional_info: Optional[ColombiaAdditionalInfo] = Field(default=UNSET, alias="colombiaAdditionalInfo")


class AdditionalInfoResponseDict(TypedDict):
    malaysia_additional_info: NotRequired[MalaysiaAdditionalInfoDict]
    israel_additional_info: NotRequired[IsraelAdditionalInfoDict]
    estonia_additional_info: NotRequired[EstoniaAdditionalInfoDict]
    canada_additional_info: NotRequired[CanadaAdditionalInfoDict]
    brazil_additional_info: NotRequired[BrazilAdditionalInfoDict]
    spain_additional_info: NotRequired[SpainAdditionalInfoDict]
    kenya_additional_info: NotRequired[KenyaAdditionalInfoDict]
    south_korea_additional_info: NotRequired[SouthKoreaAdditionalInfoDict]
    turkey_additional_info: NotRequired[TurkeyAdditionalInfoDict]
    georgia_additional_info: NotRequired[GeorgiaAdditionalInfoDict]
    italy_additional_info: NotRequired[ItalyAdditionalInfoDict]
    romania_additional_info: NotRequired[RomaniaAdditionalInfoDict]
    ukraine_additional_info: NotRequired[UkraineAdditionalInfoDict]
    poland_additional_info: NotRequired[PolandAdditionalInfoDict]
    saudi_arabia_additional_info: NotRequired[SaudiArabiaAdditionalInfoDict]
    india_additional_info: NotRequired[IndiaAdditionalInfoDict]
    indonesia_additional_info: NotRequired[IndonesiaAdditionalInfoDict]
    vietnam_additional_info: NotRequired[VietnamAdditionalInfoDict]
    egypt_additional_info: NotRequired[EgyptAdditionalInfoDict]
    greece_additional_info: NotRequired[GreeceAdditionalInfoDict]
    uzbekistan_additional_info: NotRequired[UzbekistanAdditionalInfoDict]
    philippines_additional_info: NotRequired[PhilippinesAdditionalInfoDict]
    belgium_additional_info: NotRequired[BelgiumAdditionalInfoDict]
    chile_additional_info: NotRequired[ChileAdditionalInfoDict]
    france_additional_info: NotRequired[FranceAdditionalInfoDict]
    monaco_additional_info: NotRequired[MonacoAdditionalInfoDict]
    germany_additional_info: NotRequired[GermanyAdditionalInfoDict]
    mexico_additional_info: NotRequired[MexicoAdditionalInfoDict]
    colombia_additional_info: NotRequired[ColombiaAdditionalInfoDict]
