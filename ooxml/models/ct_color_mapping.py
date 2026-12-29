from __future__ import annotations

from dataclasses import dataclass, field

from ooxml.models.ct_office_art_extension_list import CtOfficeArtExtensionList
from ooxml.models.st_color_scheme_index import StColorSchemeIndex

__NAMESPACE__ = "http://schemas.openxmlformats.org/drawingml/2006/main"


@dataclass(kw_only=True)
class CtColorMapping:
    class Meta:
        name = "CT_ColorMapping"

    ext_lst: CtOfficeArtExtensionList | None = field(
        default=None,
        metadata={
            "name": "extLst",
            "type": "Element",
            "namespace": "http://schemas.openxmlformats.org/drawingml/2006/main",
        },
    )
    bg1: StColorSchemeIndex = field(
        metadata={
            "type": "Attribute",
        }
    )
    tx1: StColorSchemeIndex = field(
        metadata={
            "type": "Attribute",
        }
    )
    bg2: StColorSchemeIndex = field(
        metadata={
            "type": "Attribute",
        }
    )
    tx2: StColorSchemeIndex = field(
        metadata={
            "type": "Attribute",
        }
    )
    accent1: StColorSchemeIndex = field(
        metadata={
            "type": "Attribute",
        }
    )
    accent2: StColorSchemeIndex = field(
        metadata={
            "type": "Attribute",
        }
    )
    accent3: StColorSchemeIndex = field(
        metadata={
            "type": "Attribute",
        }
    )
    accent4: StColorSchemeIndex = field(
        metadata={
            "type": "Attribute",
        }
    )
    accent5: StColorSchemeIndex = field(
        metadata={
            "type": "Attribute",
        }
    )
    accent6: StColorSchemeIndex = field(
        metadata={
            "type": "Attribute",
        }
    )
    hlink: StColorSchemeIndex = field(
        metadata={
            "type": "Attribute",
        }
    )
    fol_hlink: StColorSchemeIndex = field(
        metadata={
            "name": "folHlink",
            "type": "Attribute",
        }
    )
