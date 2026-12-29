from __future__ import annotations

from dataclasses import dataclass, field

from ooxml.models.st_preset_line_dash_val import StPresetLineDashVal

__NAMESPACE__ = "http://schemas.openxmlformats.org/drawingml/2006/main"


@dataclass(kw_only=True)
class CtPresetLineDashProperties:
    class Meta:
        name = "CT_PresetLineDashProperties"

    val: StPresetLineDashVal | None = field(
        default=None,
        metadata={
            "type": "Attribute",
        },
    )
