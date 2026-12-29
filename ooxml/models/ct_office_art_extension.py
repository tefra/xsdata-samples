from __future__ import annotations

from dataclasses import dataclass, field

__NAMESPACE__ = "http://schemas.openxmlformats.org/drawingml/2006/main"


@dataclass(kw_only=True)
class CtOfficeArtExtension:
    class Meta:
        name = "CT_OfficeArtExtension"

    any_element: list[object] = field(
        default_factory=list,
        metadata={
            "type": "Wildcard",
            "namespace": "##any",
        },
    )
    uri: str = field(
        metadata={
            "type": "Attribute",
        }
    )
