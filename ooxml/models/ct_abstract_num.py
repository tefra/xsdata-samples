from __future__ import annotations

from dataclasses import dataclass, field

from ooxml.models.ct_long_hex_number import CtLongHexNumber
from ooxml.models.ct_lvl_2 import CtLvl2
from ooxml.models.ct_multi_level_type import CtMultiLevelType
from ooxml.models.ct_string_2 import CtString2

__NAMESPACE__ = "http://schemas.openxmlformats.org/wordprocessingml/2006/main"


@dataclass(kw_only=True)
class CtAbstractNum:
    class Meta:
        name = "CT_AbstractNum"

    nsid: CtLongHexNumber | None = field(
        default=None,
        metadata={
            "type": "Element",
            "namespace": "http://schemas.openxmlformats.org/wordprocessingml/2006/main",
        },
    )
    multi_level_type: CtMultiLevelType | None = field(
        default=None,
        metadata={
            "name": "multiLevelType",
            "type": "Element",
            "namespace": "http://schemas.openxmlformats.org/wordprocessingml/2006/main",
        },
    )
    tmpl: CtLongHexNumber | None = field(
        default=None,
        metadata={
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
    style_link: CtString2 | None = field(
        default=None,
        metadata={
            "name": "styleLink",
            "type": "Element",
            "namespace": "http://schemas.openxmlformats.org/wordprocessingml/2006/main",
        },
    )
    num_style_link: CtString2 | None = field(
        default=None,
        metadata={
            "name": "numStyleLink",
            "type": "Element",
            "namespace": "http://schemas.openxmlformats.org/wordprocessingml/2006/main",
        },
    )
    lvl: list[CtLvl2] = field(
        default_factory=list,
        metadata={
            "type": "Element",
            "namespace": "http://schemas.openxmlformats.org/wordprocessingml/2006/main",
            "max_occurs": 9,
        },
    )
    abstract_num_id: int = field(
        metadata={
            "name": "abstractNumId",
            "type": "Attribute",
            "namespace": "http://schemas.openxmlformats.org/wordprocessingml/2006/main",
        }
    )
