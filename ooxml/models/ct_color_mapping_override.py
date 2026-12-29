from __future__ import annotations

from dataclasses import dataclass, field

from ooxml.models.ct_color_mapping import CtColorMapping
from ooxml.models.ct_empty_element import CtEmptyElement

__NAMESPACE__ = "http://schemas.openxmlformats.org/drawingml/2006/main"


@dataclass(kw_only=True)
class CtColorMappingOverride:
    class Meta:
        name = "CT_ColorMappingOverride"

    master_clr_mapping_or_override_clr_mapping: (
        CtEmptyElement | CtColorMapping
    ) = field(
        metadata={
            "type": "Elements",
            "choices": (
                {
                    "name": "masterClrMapping",
                    "type": CtEmptyElement,
                    "namespace": "http://schemas.openxmlformats.org/drawingml/2006/main",
                },
                {
                    "name": "overrideClrMapping",
                    "type": CtColorMapping,
                    "namespace": "http://schemas.openxmlformats.org/drawingml/2006/main",
                },
            ),
        }
    )
