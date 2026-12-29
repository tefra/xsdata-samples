from __future__ import annotations

from dataclasses import dataclass

from ooxml.models.ct_style_definition import CtStyleDefinition

__NAMESPACE__ = "http://schemas.openxmlformats.org/drawingml/2006/diagram"


@dataclass(kw_only=True)
class StyleDef(CtStyleDefinition):
    class Meta:
        name = "styleDef"
        namespace = "http://schemas.openxmlformats.org/drawingml/2006/diagram"
