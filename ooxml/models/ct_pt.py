from __future__ import annotations

from dataclasses import dataclass, field

from ooxml.models.ct_elem_prop_set import CtElemPropSet
from ooxml.models.ct_office_art_extension_list import CtOfficeArtExtensionList
from ooxml.models.ct_shape_properties import CtShapeProperties
from ooxml.models.ct_text_body import CtTextBody
from ooxml.models.st_pt_type import StPtType

__NAMESPACE__ = "http://schemas.openxmlformats.org/drawingml/2006/diagram"


@dataclass(kw_only=True)
class CtPt:
    class Meta:
        name = "CT_Pt"

    pr_set: CtElemPropSet | None = field(
        default=None,
        metadata={
            "name": "prSet",
            "type": "Element",
            "namespace": "http://schemas.openxmlformats.org/drawingml/2006/diagram",
        },
    )
    sp_pr: CtShapeProperties | None = field(
        default=None,
        metadata={
            "name": "spPr",
            "type": "Element",
            "namespace": "http://schemas.openxmlformats.org/drawingml/2006/diagram",
        },
    )
    t: CtTextBody | None = field(
        default=None,
        metadata={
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
    model_id: int | str = field(
        metadata={
            "name": "modelId",
            "type": "Attribute",
        }
    )
    type_value: StPtType = field(
        default=StPtType.NODE,
        metadata={
            "name": "type",
            "type": "Attribute",
        },
    )
    cxn_id: int | str = field(
        default=0,
        metadata={
            "name": "cxnId",
            "type": "Attribute",
        },
    )
