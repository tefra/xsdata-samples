from __future__ import annotations

from dataclasses import dataclass, field

from ooxml.models.st_tab_jc import StTabJc
from ooxml.models.st_tab_tlc import StTabTlc

__NAMESPACE__ = "http://schemas.openxmlformats.org/wordprocessingml/2006/main"


@dataclass(kw_only=True)
class CtTabStop:
    class Meta:
        name = "CT_TabStop"

    val: StTabJc = field(
        metadata={
            "type": "Attribute",
            "namespace": "http://schemas.openxmlformats.org/wordprocessingml/2006/main",
        }
    )
    leader: StTabTlc | None = field(
        default=None,
        metadata={
            "type": "Attribute",
            "namespace": "http://schemas.openxmlformats.org/wordprocessingml/2006/main",
        },
    )
    pos: int | str = field(
        metadata={
            "type": "Attribute",
            "namespace": "http://schemas.openxmlformats.org/wordprocessingml/2006/main",
        }
    )
