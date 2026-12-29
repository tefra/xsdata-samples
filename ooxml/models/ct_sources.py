from __future__ import annotations

from dataclasses import dataclass, field

from ooxml.models.ct_source_type import CtSourceType

__NAMESPACE__ = (
    "http://schemas.openxmlformats.org/officeDocument/2006/bibliography"
)


@dataclass(kw_only=True)
class CtSources:
    class Meta:
        name = "CT_Sources"

    source: list[CtSourceType] = field(
        default_factory=list,
        metadata={
            "name": "Source",
            "type": "Element",
            "namespace": "http://schemas.openxmlformats.org/officeDocument/2006/bibliography",
        },
    )
    selected_style: str | None = field(
        default=None,
        metadata={
            "name": "SelectedStyle",
            "type": "Attribute",
        },
    )
    style_name: str | None = field(
        default=None,
        metadata={
            "name": "StyleName",
            "type": "Attribute",
        },
    )
    uri: str | None = field(
        default=None,
        metadata={
            "name": "URI",
            "type": "Attribute",
        },
    )
