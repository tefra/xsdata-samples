from __future__ import annotations

from dataclasses import dataclass, field

from ooxml.models.ct_tlanim_variant import CtTlanimVariant
from ooxml.models.st_tltime_indefinite import StTltimeIndefinite

__NAMESPACE__ = "http://schemas.openxmlformats.org/presentationml/2006/main"


@dataclass(kw_only=True)
class CtTltimeAnimateValue:
    class Meta:
        name = "CT_TLTimeAnimateValue"

    val: CtTlanimVariant | None = field(
        default=None,
        metadata={
            "type": "Element",
            "namespace": "http://schemas.openxmlformats.org/presentationml/2006/main",
        },
    )
    tm: int | str | StTltimeIndefinite = field(
        default=StTltimeIndefinite.INDEFINITE,
        metadata={
            "type": "Attribute",
        },
    )
    fmla: str = field(
        default="",
        metadata={
            "type": "Attribute",
        },
    )
