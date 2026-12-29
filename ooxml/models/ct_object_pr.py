from __future__ import annotations

from dataclasses import dataclass, field

from ooxml.models.ct_object_anchor import CtObjectAnchor

__NAMESPACE__ = "http://schemas.openxmlformats.org/spreadsheetml/2006/main"


@dataclass(kw_only=True)
class CtObjectPr:
    class Meta:
        name = "CT_ObjectPr"

    anchor: CtObjectAnchor = field(
        metadata={
            "type": "Element",
            "namespace": "http://schemas.openxmlformats.org/spreadsheetml/2006/main",
        }
    )
    locked: bool = field(
        default=True,
        metadata={
            "type": "Attribute",
        },
    )
    default_size: bool = field(
        default=True,
        metadata={
            "name": "defaultSize",
            "type": "Attribute",
        },
    )
    print: bool = field(
        default=True,
        metadata={
            "type": "Attribute",
        },
    )
    disabled: bool = field(
        default=False,
        metadata={
            "type": "Attribute",
        },
    )
    ui_object: bool = field(
        default=False,
        metadata={
            "name": "uiObject",
            "type": "Attribute",
        },
    )
    auto_fill: bool = field(
        default=True,
        metadata={
            "name": "autoFill",
            "type": "Attribute",
        },
    )
    auto_line: bool = field(
        default=True,
        metadata={
            "name": "autoLine",
            "type": "Attribute",
        },
    )
    auto_pict: bool = field(
        default=True,
        metadata={
            "name": "autoPict",
            "type": "Attribute",
        },
    )
    macro: str | None = field(
        default=None,
        metadata={
            "type": "Attribute",
        },
    )
    alt_text: str | None = field(
        default=None,
        metadata={
            "name": "altText",
            "type": "Attribute",
        },
    )
    dde: bool = field(
        default=False,
        metadata={
            "type": "Attribute",
        },
    )
    id: str | None = field(
        default=None,
        metadata={
            "type": "Attribute",
            "namespace": "http://schemas.openxmlformats.org/officeDocument/2006/relationships",
        },
    )
