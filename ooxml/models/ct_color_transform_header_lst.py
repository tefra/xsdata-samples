from __future__ import annotations

from dataclasses import dataclass, field

from ooxml.models.ct_color_transform_header import CtColorTransformHeader

__NAMESPACE__ = "http://schemas.openxmlformats.org/drawingml/2006/diagram"


@dataclass(kw_only=True)
class CtColorTransformHeaderLst:
    class Meta:
        name = "CT_ColorTransformHeaderLst"

    colors_def_hdr: list[CtColorTransformHeader] = field(
        default_factory=list,
        metadata={
            "name": "colorsDefHdr",
            "type": "Element",
            "namespace": "http://schemas.openxmlformats.org/drawingml/2006/diagram",
        },
    )
