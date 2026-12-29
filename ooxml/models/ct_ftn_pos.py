from __future__ import annotations

from dataclasses import dataclass, field

from ooxml.models.st_ftn_pos import StFtnPos

__NAMESPACE__ = "http://schemas.openxmlformats.org/wordprocessingml/2006/main"


@dataclass(kw_only=True)
class CtFtnPos:
    class Meta:
        name = "CT_FtnPos"

    val: StFtnPos = field(
        metadata={
            "type": "Attribute",
            "namespace": "http://schemas.openxmlformats.org/wordprocessingml/2006/main",
        }
    )
