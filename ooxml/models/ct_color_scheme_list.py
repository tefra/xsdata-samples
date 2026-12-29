from __future__ import annotations

from dataclasses import dataclass, field

from ooxml.models.ct_color_scheme_and_mapping import CtColorSchemeAndMapping

__NAMESPACE__ = "http://schemas.openxmlformats.org/drawingml/2006/main"


@dataclass(kw_only=True)
class CtColorSchemeList:
    class Meta:
        name = "CT_ColorSchemeList"

    extra_clr_scheme: list[CtColorSchemeAndMapping] = field(
        default_factory=list,
        metadata={
            "name": "extraClrScheme",
            "type": "Element",
            "namespace": "http://schemas.openxmlformats.org/drawingml/2006/main",
        },
    )
