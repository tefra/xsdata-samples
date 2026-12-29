from __future__ import annotations

from dataclasses import dataclass, field

from ooxml.models.ct_colors_1 import CtColors1
from ooxml.models.ct_office_art_extension_list import CtOfficeArtExtensionList

__NAMESPACE__ = "http://schemas.openxmlformats.org/drawingml/2006/diagram"


@dataclass(kw_only=True)
class CtCtstyleLabel:
    class Meta:
        name = "CT_CTStyleLabel"

    fill_clr_lst: CtColors1 | None = field(
        default=None,
        metadata={
            "name": "fillClrLst",
            "type": "Element",
            "namespace": "http://schemas.openxmlformats.org/drawingml/2006/diagram",
        },
    )
    lin_clr_lst: CtColors1 | None = field(
        default=None,
        metadata={
            "name": "linClrLst",
            "type": "Element",
            "namespace": "http://schemas.openxmlformats.org/drawingml/2006/diagram",
        },
    )
    effect_clr_lst: CtColors1 | None = field(
        default=None,
        metadata={
            "name": "effectClrLst",
            "type": "Element",
            "namespace": "http://schemas.openxmlformats.org/drawingml/2006/diagram",
        },
    )
    tx_lin_clr_lst: CtColors1 | None = field(
        default=None,
        metadata={
            "name": "txLinClrLst",
            "type": "Element",
            "namespace": "http://schemas.openxmlformats.org/drawingml/2006/diagram",
        },
    )
    tx_fill_clr_lst: CtColors1 | None = field(
        default=None,
        metadata={
            "name": "txFillClrLst",
            "type": "Element",
            "namespace": "http://schemas.openxmlformats.org/drawingml/2006/diagram",
        },
    )
    tx_effect_clr_lst: CtColors1 | None = field(
        default=None,
        metadata={
            "name": "txEffectClrLst",
            "type": "Element",
            "namespace": "http://schemas.openxmlformats.org/drawingml/2006/diagram",
        },
    )
    ext_lst: CtOfficeArtExtensionList | None = field(
        default=None,
        metadata={
            "name": "extLst",
            "type": "Element",
            "namespace": "http://schemas.openxmlformats.org/drawingml/2006/diagram",
        },
    )
    name: str = field(
        metadata={
            "type": "Attribute",
        }
    )
