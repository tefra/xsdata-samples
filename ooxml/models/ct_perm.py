from __future__ import annotations

from dataclasses import dataclass, field

from ooxml.models.st_displaced_by_custom_xml import StDisplacedByCustomXml

__NAMESPACE__ = "http://schemas.openxmlformats.org/wordprocessingml/2006/main"


@dataclass(kw_only=True)
class CtPerm:
    class Meta:
        name = "CT_Perm"

    id: str = field(
        metadata={
            "type": "Attribute",
            "namespace": "http://schemas.openxmlformats.org/wordprocessingml/2006/main",
        }
    )
    displaced_by_custom_xml: StDisplacedByCustomXml | None = field(
        default=None,
        metadata={
            "name": "displacedByCustomXml",
            "type": "Attribute",
            "namespace": "http://schemas.openxmlformats.org/wordprocessingml/2006/main",
        },
    )
