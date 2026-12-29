from __future__ import annotations

from dataclasses import dataclass, field

from ooxml.models.ct_decimal_number import CtDecimalNumber
from ooxml.models.ct_lang import CtLang
from ooxml.models.ct_mail_merge_odso_fmdfield_type import (
    CtMailMergeOdsoFmdfieldType,
)
from ooxml.models.ct_on_off_2 import CtOnOff2
from ooxml.models.ct_string_2 import CtString2

__NAMESPACE__ = "http://schemas.openxmlformats.org/wordprocessingml/2006/main"


@dataclass(kw_only=True)
class CtOdsoFieldMapData:
    class Meta:
        name = "CT_OdsoFieldMapData"

    type_value: CtMailMergeOdsoFmdfieldType | None = field(
        default=None,
        metadata={
            "name": "type",
            "type": "Element",
            "namespace": "http://schemas.openxmlformats.org/wordprocessingml/2006/main",
        },
    )
    name: CtString2 | None = field(
        default=None,
        metadata={
            "type": "Element",
            "namespace": "http://schemas.openxmlformats.org/wordprocessingml/2006/main",
        },
    )
    mapped_name: CtString2 | None = field(
        default=None,
        metadata={
            "name": "mappedName",
            "type": "Element",
            "namespace": "http://schemas.openxmlformats.org/wordprocessingml/2006/main",
        },
    )
    column: CtDecimalNumber | None = field(
        default=None,
        metadata={
            "type": "Element",
            "namespace": "http://schemas.openxmlformats.org/wordprocessingml/2006/main",
        },
    )
    lid: CtLang | None = field(
        default=None,
        metadata={
            "type": "Element",
            "namespace": "http://schemas.openxmlformats.org/wordprocessingml/2006/main",
        },
    )
    dynamic_address: CtOnOff2 | None = field(
        default=None,
        metadata={
            "name": "dynamicAddress",
            "type": "Element",
            "namespace": "http://schemas.openxmlformats.org/wordprocessingml/2006/main",
        },
    )
