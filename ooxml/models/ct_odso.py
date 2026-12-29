from __future__ import annotations

from dataclasses import dataclass, field

from ooxml.models.ct_decimal_number import CtDecimalNumber
from ooxml.models.ct_mail_merge_source_type import CtMailMergeSourceType
from ooxml.models.ct_odso_field_map_data import CtOdsoFieldMapData
from ooxml.models.ct_on_off_2 import CtOnOff2
from ooxml.models.ct_rel_2 import CtRel2
from ooxml.models.ct_string_2 import CtString2

__NAMESPACE__ = "http://schemas.openxmlformats.org/wordprocessingml/2006/main"


@dataclass(kw_only=True)
class CtOdso:
    class Meta:
        name = "CT_Odso"

    udl: CtString2 | None = field(
        default=None,
        metadata={
            "type": "Element",
            "namespace": "http://schemas.openxmlformats.org/wordprocessingml/2006/main",
        },
    )
    table: CtString2 | None = field(
        default=None,
        metadata={
            "type": "Element",
            "namespace": "http://schemas.openxmlformats.org/wordprocessingml/2006/main",
        },
    )
    src: CtRel2 | None = field(
        default=None,
        metadata={
            "type": "Element",
            "namespace": "http://schemas.openxmlformats.org/wordprocessingml/2006/main",
        },
    )
    col_delim: CtDecimalNumber | None = field(
        default=None,
        metadata={
            "name": "colDelim",
            "type": "Element",
            "namespace": "http://schemas.openxmlformats.org/wordprocessingml/2006/main",
        },
    )
    type_value: CtMailMergeSourceType | None = field(
        default=None,
        metadata={
            "name": "type",
            "type": "Element",
            "namespace": "http://schemas.openxmlformats.org/wordprocessingml/2006/main",
        },
    )
    f_hdr: CtOnOff2 | None = field(
        default=None,
        metadata={
            "name": "fHdr",
            "type": "Element",
            "namespace": "http://schemas.openxmlformats.org/wordprocessingml/2006/main",
        },
    )
    field_map_data: list[CtOdsoFieldMapData] = field(
        default_factory=list,
        metadata={
            "name": "fieldMapData",
            "type": "Element",
            "namespace": "http://schemas.openxmlformats.org/wordprocessingml/2006/main",
        },
    )
    recipient_data: list[CtRel2] = field(
        default_factory=list,
        metadata={
            "name": "recipientData",
            "type": "Element",
            "namespace": "http://schemas.openxmlformats.org/wordprocessingml/2006/main",
        },
    )
