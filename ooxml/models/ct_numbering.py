from __future__ import annotations

from dataclasses import dataclass, field

from ooxml.models.ct_abstract_num import CtAbstractNum
from ooxml.models.ct_decimal_number import CtDecimalNumber
from ooxml.models.ct_num import CtNum
from ooxml.models.ct_num_pic_bullet import CtNumPicBullet

__NAMESPACE__ = "http://schemas.openxmlformats.org/wordprocessingml/2006/main"


@dataclass(kw_only=True)
class CtNumbering:
    class Meta:
        name = "CT_Numbering"

    num_pic_bullet: list[CtNumPicBullet] = field(
        default_factory=list,
        metadata={
            "name": "numPicBullet",
            "type": "Element",
            "namespace": "http://schemas.openxmlformats.org/wordprocessingml/2006/main",
        },
    )
    abstract_num: list[CtAbstractNum] = field(
        default_factory=list,
        metadata={
            "name": "abstractNum",
            "type": "Element",
            "namespace": "http://schemas.openxmlformats.org/wordprocessingml/2006/main",
        },
    )
    num: list[CtNum] = field(
        default_factory=list,
        metadata={
            "type": "Element",
            "namespace": "http://schemas.openxmlformats.org/wordprocessingml/2006/main",
        },
    )
    num_id_mac_at_cleanup: CtDecimalNumber | None = field(
        default=None,
        metadata={
            "name": "numIdMacAtCleanup",
            "type": "Element",
            "namespace": "http://schemas.openxmlformats.org/wordprocessingml/2006/main",
        },
    )
