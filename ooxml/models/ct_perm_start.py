from __future__ import annotations

from dataclasses import dataclass, field

from ooxml.models.ct_perm import CtPerm
from ooxml.models.st_ed_grp import StEdGrp

__NAMESPACE__ = "http://schemas.openxmlformats.org/wordprocessingml/2006/main"


@dataclass(kw_only=True)
class CtPermStart(CtPerm):
    class Meta:
        name = "CT_PermStart"

    ed_grp: StEdGrp | None = field(
        default=None,
        metadata={
            "name": "edGrp",
            "type": "Attribute",
            "namespace": "http://schemas.openxmlformats.org/wordprocessingml/2006/main",
        },
    )
    ed: str | None = field(
        default=None,
        metadata={
            "type": "Attribute",
            "namespace": "http://schemas.openxmlformats.org/wordprocessingml/2006/main",
        },
    )
    col_first: int | None = field(
        default=None,
        metadata={
            "name": "colFirst",
            "type": "Attribute",
            "namespace": "http://schemas.openxmlformats.org/wordprocessingml/2006/main",
        },
    )
    col_last: int | None = field(
        default=None,
        metadata={
            "name": "colLast",
            "type": "Attribute",
            "namespace": "http://schemas.openxmlformats.org/wordprocessingml/2006/main",
        },
    )
