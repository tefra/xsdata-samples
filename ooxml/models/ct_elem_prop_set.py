from __future__ import annotations

from dataclasses import dataclass, field

from ooxml.models.ct_layout_variable_property_set import (
    CtLayoutVariablePropertySet,
)
from ooxml.models.ct_shape_style import CtShapeStyle

__NAMESPACE__ = "http://schemas.openxmlformats.org/drawingml/2006/diagram"


@dataclass(kw_only=True)
class CtElemPropSet:
    class Meta:
        name = "CT_ElemPropSet"

    pres_layout_vars: CtLayoutVariablePropertySet | None = field(
        default=None,
        metadata={
            "name": "presLayoutVars",
            "type": "Element",
            "namespace": "http://schemas.openxmlformats.org/drawingml/2006/diagram",
        },
    )
    style: CtShapeStyle | None = field(
        default=None,
        metadata={
            "type": "Element",
            "namespace": "http://schemas.openxmlformats.org/drawingml/2006/diagram",
        },
    )
    pres_assoc_id: int | str | None = field(
        default=None,
        metadata={
            "name": "presAssocID",
            "type": "Attribute",
        },
    )
    pres_name: str | None = field(
        default=None,
        metadata={
            "name": "presName",
            "type": "Attribute",
        },
    )
    pres_style_lbl: str | None = field(
        default=None,
        metadata={
            "name": "presStyleLbl",
            "type": "Attribute",
        },
    )
    pres_style_idx: int | None = field(
        default=None,
        metadata={
            "name": "presStyleIdx",
            "type": "Attribute",
        },
    )
    pres_style_cnt: int | None = field(
        default=None,
        metadata={
            "name": "presStyleCnt",
            "type": "Attribute",
        },
    )
    lo_type_id: str | None = field(
        default=None,
        metadata={
            "name": "loTypeId",
            "type": "Attribute",
        },
    )
    lo_cat_id: str | None = field(
        default=None,
        metadata={
            "name": "loCatId",
            "type": "Attribute",
        },
    )
    qs_type_id: str | None = field(
        default=None,
        metadata={
            "name": "qsTypeId",
            "type": "Attribute",
        },
    )
    qs_cat_id: str | None = field(
        default=None,
        metadata={
            "name": "qsCatId",
            "type": "Attribute",
        },
    )
    cs_type_id: str | None = field(
        default=None,
        metadata={
            "name": "csTypeId",
            "type": "Attribute",
        },
    )
    cs_cat_id: str | None = field(
        default=None,
        metadata={
            "name": "csCatId",
            "type": "Attribute",
        },
    )
    coherent3_doff: bool | None = field(
        default=None,
        metadata={
            "name": "coherent3DOff",
            "type": "Attribute",
        },
    )
    phldr_t: str | None = field(
        default=None,
        metadata={
            "name": "phldrT",
            "type": "Attribute",
        },
    )
    phldr: bool | None = field(
        default=None,
        metadata={
            "type": "Attribute",
        },
    )
    cust_ang: int | None = field(
        default=None,
        metadata={
            "name": "custAng",
            "type": "Attribute",
        },
    )
    cust_flip_vert: bool | None = field(
        default=None,
        metadata={
            "name": "custFlipVert",
            "type": "Attribute",
        },
    )
    cust_flip_hor: bool | None = field(
        default=None,
        metadata={
            "name": "custFlipHor",
            "type": "Attribute",
        },
    )
    cust_sz_x: int | None = field(
        default=None,
        metadata={
            "name": "custSzX",
            "type": "Attribute",
        },
    )
    cust_sz_y: int | None = field(
        default=None,
        metadata={
            "name": "custSzY",
            "type": "Attribute",
        },
    )
    cust_scale_x: str | None = field(
        default=None,
        metadata={
            "name": "custScaleX",
            "type": "Attribute",
        },
    )
    cust_scale_y: str | None = field(
        default=None,
        metadata={
            "name": "custScaleY",
            "type": "Attribute",
        },
    )
    cust_t: bool | None = field(
        default=None,
        metadata={
            "name": "custT",
            "type": "Attribute",
        },
    )
    cust_lin_fact_x: str | None = field(
        default=None,
        metadata={
            "name": "custLinFactX",
            "type": "Attribute",
        },
    )
    cust_lin_fact_y: str | None = field(
        default=None,
        metadata={
            "name": "custLinFactY",
            "type": "Attribute",
        },
    )
    cust_lin_fact_neighbor_x: str | None = field(
        default=None,
        metadata={
            "name": "custLinFactNeighborX",
            "type": "Attribute",
        },
    )
    cust_lin_fact_neighbor_y: str | None = field(
        default=None,
        metadata={
            "name": "custLinFactNeighborY",
            "type": "Attribute",
        },
    )
    cust_rad_scale_rad: str | None = field(
        default=None,
        metadata={
            "name": "custRadScaleRad",
            "type": "Attribute",
        },
    )
    cust_rad_scale_inc: str | None = field(
        default=None,
        metadata={
            "name": "custRadScaleInc",
            "type": "Attribute",
        },
    )
