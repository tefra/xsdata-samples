from __future__ import annotations

from dataclasses import dataclass, field

from ooxml.models.st_dgm_build_step import StDgmBuildStep

__NAMESPACE__ = "http://schemas.openxmlformats.org/drawingml/2006/main"


@dataclass(kw_only=True)
class CtAnimationDgmElement:
    class Meta:
        name = "CT_AnimationDgmElement"

    id: str = field(
        default="{00000000-0000-0000-0000-000000000000}",
        metadata={
            "type": "Attribute",
            "pattern": r"^(?:\{[0-9A-F]{8}-[0-9A-F]{4}-[0-9A-F]{4}-[0-9A-F]{4}-[0-9A-F]{12}\})$",
        },
    )
    bld_step: StDgmBuildStep = field(
        default=StDgmBuildStep.SP,
        metadata={
            "name": "bldStep",
            "type": "Attribute",
        },
    )
