from __future__ import annotations

from dataclasses import dataclass, field

__NAMESPACE__ = "http://schemas.openxmlformats.org/drawingml/2006/main"


@dataclass(kw_only=True)
class CtTextNormalAutofit:
    class Meta:
        name = "CT_TextNormalAutofit"

    font_scale: int | str = field(
        default="100%",
        metadata={
            "name": "fontScale",
            "type": "Attribute",
        },
    )
    ln_spc_reduction: int | str = field(
        default="0%",
        metadata={
            "name": "lnSpcReduction",
            "type": "Attribute",
        },
    )
