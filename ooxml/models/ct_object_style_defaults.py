from __future__ import annotations

from dataclasses import dataclass, field

from ooxml.models.ct_default_shape_definition import CtDefaultShapeDefinition
from ooxml.models.ct_office_art_extension_list import CtOfficeArtExtensionList

__NAMESPACE__ = "http://schemas.openxmlformats.org/drawingml/2006/main"


@dataclass(kw_only=True)
class CtObjectStyleDefaults:
    class Meta:
        name = "CT_ObjectStyleDefaults"

    sp_def: CtDefaultShapeDefinition | None = field(
        default=None,
        metadata={
            "name": "spDef",
            "type": "Element",
            "namespace": "http://schemas.openxmlformats.org/drawingml/2006/main",
        },
    )
    ln_def: CtDefaultShapeDefinition | None = field(
        default=None,
        metadata={
            "name": "lnDef",
            "type": "Element",
            "namespace": "http://schemas.openxmlformats.org/drawingml/2006/main",
        },
    )
    tx_def: CtDefaultShapeDefinition | None = field(
        default=None,
        metadata={
            "name": "txDef",
            "type": "Element",
            "namespace": "http://schemas.openxmlformats.org/drawingml/2006/main",
        },
    )
    ext_lst: CtOfficeArtExtensionList | None = field(
        default=None,
        metadata={
            "name": "extLst",
            "type": "Element",
            "namespace": "http://schemas.openxmlformats.org/drawingml/2006/main",
        },
    )
