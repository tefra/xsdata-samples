from __future__ import annotations

from dataclasses import dataclass, field

from ooxml.models.st_phonetic_alignment import StPhoneticAlignment
from ooxml.models.st_phonetic_type import StPhoneticType

__NAMESPACE__ = "http://schemas.openxmlformats.org/spreadsheetml/2006/main"


@dataclass(kw_only=True)
class CtPhoneticPr:
    class Meta:
        name = "CT_PhoneticPr"

    font_id: int = field(
        metadata={
            "name": "fontId",
            "type": "Attribute",
        }
    )
    type_value: StPhoneticType = field(
        default=StPhoneticType.FULLWIDTH_KATAKANA,
        metadata={
            "name": "type",
            "type": "Attribute",
        },
    )
    alignment: StPhoneticAlignment = field(
        default=StPhoneticAlignment.LEFT,
        metadata={
            "type": "Attribute",
        },
    )
