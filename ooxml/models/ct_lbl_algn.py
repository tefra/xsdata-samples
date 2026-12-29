from __future__ import annotations

from dataclasses import dataclass, field

from ooxml.models.st_lbl_algn import StLblAlgn

__NAMESPACE__ = "http://schemas.openxmlformats.org/drawingml/2006/chart"


@dataclass(kw_only=True)
class CtLblAlgn:
    class Meta:
        name = "CT_LblAlgn"

    val: StLblAlgn = field(
        metadata={
            "type": "Attribute",
        }
    )
