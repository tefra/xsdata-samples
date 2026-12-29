from __future__ import annotations

from dataclasses import dataclass, field
from typing import ForwardRef

from ooxml.models.ct_algorithm import CtAlgorithm
from ooxml.models.ct_constraints import CtConstraints
from ooxml.models.ct_layout_variable_property_set import (
    CtLayoutVariablePropertySet,
)
from ooxml.models.ct_office_art_extension_list import CtOfficeArtExtensionList
from ooxml.models.ct_presentation_of import CtPresentationOf
from ooxml.models.ct_rules_1 import CtRules1
from ooxml.models.ct_shape_1 import CtShape1
from ooxml.models.st_anim_lvl_str import StAnimLvlStr
from ooxml.models.st_anim_one_str import StAnimOneStr
from ooxml.models.st_axis_type import StAxisType
from ooxml.models.st_child_order_type import StChildOrderType
from ooxml.models.st_direction_1 import StDirection1
from ooxml.models.st_element_type import StElementType
from ooxml.models.st_function_argument import StFunctionArgument
from ooxml.models.st_function_operator import StFunctionOperator
from ooxml.models.st_function_type import StFunctionType
from ooxml.models.st_hier_branch_style import StHierBranchStyle
from ooxml.models.st_resize_handles_str import StResizeHandlesStr

__NAMESPACE__ = "http://schemas.openxmlformats.org/drawingml/2006/diagram"


@dataclass(kw_only=True)
class CtLayoutNode:
    class Meta:
        name = "CT_LayoutNode"

    choice: list[
        CtAlgorithm
        | CtShape1
        | CtPresentationOf
        | CtConstraints
        | CtRules1
        | CtLayoutVariablePropertySet
        | CtForEach
        | CtLayoutNode
        | CtChoose
        | CtOfficeArtExtensionList
    ] = field(
        default_factory=list,
        metadata={
            "type": "Elements",
            "choices": (
                {
                    "name": "alg",
                    "type": CtAlgorithm,
                    "namespace": "http://schemas.openxmlformats.org/drawingml/2006/diagram",
                },
                {
                    "name": "shape",
                    "type": CtShape1,
                    "namespace": "http://schemas.openxmlformats.org/drawingml/2006/diagram",
                },
                {
                    "name": "presOf",
                    "type": CtPresentationOf,
                    "namespace": "http://schemas.openxmlformats.org/drawingml/2006/diagram",
                },
                {
                    "name": "constrLst",
                    "type": CtConstraints,
                    "namespace": "http://schemas.openxmlformats.org/drawingml/2006/diagram",
                },
                {
                    "name": "ruleLst",
                    "type": CtRules1,
                    "namespace": "http://schemas.openxmlformats.org/drawingml/2006/diagram",
                },
                {
                    "name": "varLst",
                    "type": CtLayoutVariablePropertySet,
                    "namespace": "http://schemas.openxmlformats.org/drawingml/2006/diagram",
                },
                {
                    "name": "forEach",
                    "type": ForwardRef("CtForEach"),
                    "namespace": "http://schemas.openxmlformats.org/drawingml/2006/diagram",
                },
                {
                    "name": "layoutNode",
                    "type": ForwardRef("CtLayoutNode"),
                    "namespace": "http://schemas.openxmlformats.org/drawingml/2006/diagram",
                },
                {
                    "name": "choose",
                    "type": ForwardRef("CtChoose"),
                    "namespace": "http://schemas.openxmlformats.org/drawingml/2006/diagram",
                },
                {
                    "name": "extLst",
                    "type": CtOfficeArtExtensionList,
                    "namespace": "http://schemas.openxmlformats.org/drawingml/2006/diagram",
                },
            ),
        },
    )
    name: str = field(
        default="",
        metadata={
            "type": "Attribute",
        },
    )
    style_lbl: str = field(
        default="",
        metadata={
            "name": "styleLbl",
            "type": "Attribute",
        },
    )
    ch_order: StChildOrderType = field(
        default=StChildOrderType.B,
        metadata={
            "name": "chOrder",
            "type": "Attribute",
        },
    )
    move_with: str = field(
        default="",
        metadata={
            "name": "moveWith",
            "type": "Attribute",
        },
    )


@dataclass(kw_only=True)
class CtForEach:
    class Meta:
        name = "CT_ForEach"

    choice: list[
        CtAlgorithm
        | CtShape1
        | CtPresentationOf
        | CtConstraints
        | CtRules1
        | CtForEach
        | CtLayoutNode
        | CtChoose
        | CtOfficeArtExtensionList
    ] = field(
        default_factory=list,
        metadata={
            "type": "Elements",
            "choices": (
                {
                    "name": "alg",
                    "type": CtAlgorithm,
                    "namespace": "http://schemas.openxmlformats.org/drawingml/2006/diagram",
                },
                {
                    "name": "shape",
                    "type": CtShape1,
                    "namespace": "http://schemas.openxmlformats.org/drawingml/2006/diagram",
                },
                {
                    "name": "presOf",
                    "type": CtPresentationOf,
                    "namespace": "http://schemas.openxmlformats.org/drawingml/2006/diagram",
                },
                {
                    "name": "constrLst",
                    "type": CtConstraints,
                    "namespace": "http://schemas.openxmlformats.org/drawingml/2006/diagram",
                },
                {
                    "name": "ruleLst",
                    "type": CtRules1,
                    "namespace": "http://schemas.openxmlformats.org/drawingml/2006/diagram",
                },
                {
                    "name": "forEach",
                    "type": ForwardRef("CtForEach"),
                    "namespace": "http://schemas.openxmlformats.org/drawingml/2006/diagram",
                },
                {
                    "name": "layoutNode",
                    "type": CtLayoutNode,
                    "namespace": "http://schemas.openxmlformats.org/drawingml/2006/diagram",
                },
                {
                    "name": "choose",
                    "type": ForwardRef("CtChoose"),
                    "namespace": "http://schemas.openxmlformats.org/drawingml/2006/diagram",
                },
                {
                    "name": "extLst",
                    "type": CtOfficeArtExtensionList,
                    "namespace": "http://schemas.openxmlformats.org/drawingml/2006/diagram",
                },
            ),
        },
    )
    name: str = field(
        default="",
        metadata={
            "type": "Attribute",
        },
    )
    ref: str = field(
        default="",
        metadata={
            "type": "Attribute",
        },
    )
    axis: list[StAxisType] = field(
        default_factory=lambda: [
            StAxisType.NONE,
        ],
        metadata={
            "type": "Attribute",
            "tokens": True,
        },
    )
    pt_type: list[StElementType] = field(
        default_factory=lambda: [
            StElementType.ALL,
        ],
        metadata={
            "name": "ptType",
            "type": "Attribute",
            "tokens": True,
        },
    )
    hide_last_trans: list[bool] = field(
        default_factory=lambda: [
            True,
        ],
        metadata={
            "name": "hideLastTrans",
            "type": "Attribute",
            "tokens": True,
        },
    )
    st: list[int] = field(
        default_factory=lambda: [
            1,
        ],
        metadata={
            "type": "Attribute",
            "tokens": True,
        },
    )
    cnt: list[int] = field(
        default_factory=lambda: [
            0,
        ],
        metadata={
            "type": "Attribute",
            "tokens": True,
        },
    )
    step: list[int] = field(
        default_factory=lambda: [
            1,
        ],
        metadata={
            "type": "Attribute",
            "tokens": True,
        },
    )


@dataclass(kw_only=True)
class CtOtherwise:
    class Meta:
        name = "CT_Otherwise"

    choice: list[
        CtAlgorithm
        | CtShape1
        | CtPresentationOf
        | CtConstraints
        | CtRules1
        | CtForEach
        | CtLayoutNode
        | CtChoose
        | CtOfficeArtExtensionList
    ] = field(
        default_factory=list,
        metadata={
            "type": "Elements",
            "choices": (
                {
                    "name": "alg",
                    "type": CtAlgorithm,
                    "namespace": "http://schemas.openxmlformats.org/drawingml/2006/diagram",
                },
                {
                    "name": "shape",
                    "type": CtShape1,
                    "namespace": "http://schemas.openxmlformats.org/drawingml/2006/diagram",
                },
                {
                    "name": "presOf",
                    "type": CtPresentationOf,
                    "namespace": "http://schemas.openxmlformats.org/drawingml/2006/diagram",
                },
                {
                    "name": "constrLst",
                    "type": CtConstraints,
                    "namespace": "http://schemas.openxmlformats.org/drawingml/2006/diagram",
                },
                {
                    "name": "ruleLst",
                    "type": CtRules1,
                    "namespace": "http://schemas.openxmlformats.org/drawingml/2006/diagram",
                },
                {
                    "name": "forEach",
                    "type": CtForEach,
                    "namespace": "http://schemas.openxmlformats.org/drawingml/2006/diagram",
                },
                {
                    "name": "layoutNode",
                    "type": CtLayoutNode,
                    "namespace": "http://schemas.openxmlformats.org/drawingml/2006/diagram",
                },
                {
                    "name": "choose",
                    "type": ForwardRef("CtChoose"),
                    "namespace": "http://schemas.openxmlformats.org/drawingml/2006/diagram",
                },
                {
                    "name": "extLst",
                    "type": CtOfficeArtExtensionList,
                    "namespace": "http://schemas.openxmlformats.org/drawingml/2006/diagram",
                },
            ),
        },
    )
    name: str = field(
        default="",
        metadata={
            "type": "Attribute",
        },
    )


@dataclass(kw_only=True)
class CtWhen:
    class Meta:
        name = "CT_When"

    choice: list[
        CtAlgorithm
        | CtShape1
        | CtPresentationOf
        | CtConstraints
        | CtRules1
        | CtForEach
        | CtLayoutNode
        | CtChoose
        | CtOfficeArtExtensionList
    ] = field(
        default_factory=list,
        metadata={
            "type": "Elements",
            "choices": (
                {
                    "name": "alg",
                    "type": CtAlgorithm,
                    "namespace": "http://schemas.openxmlformats.org/drawingml/2006/diagram",
                },
                {
                    "name": "shape",
                    "type": CtShape1,
                    "namespace": "http://schemas.openxmlformats.org/drawingml/2006/diagram",
                },
                {
                    "name": "presOf",
                    "type": CtPresentationOf,
                    "namespace": "http://schemas.openxmlformats.org/drawingml/2006/diagram",
                },
                {
                    "name": "constrLst",
                    "type": CtConstraints,
                    "namespace": "http://schemas.openxmlformats.org/drawingml/2006/diagram",
                },
                {
                    "name": "ruleLst",
                    "type": CtRules1,
                    "namespace": "http://schemas.openxmlformats.org/drawingml/2006/diagram",
                },
                {
                    "name": "forEach",
                    "type": CtForEach,
                    "namespace": "http://schemas.openxmlformats.org/drawingml/2006/diagram",
                },
                {
                    "name": "layoutNode",
                    "type": CtLayoutNode,
                    "namespace": "http://schemas.openxmlformats.org/drawingml/2006/diagram",
                },
                {
                    "name": "choose",
                    "type": ForwardRef("CtChoose"),
                    "namespace": "http://schemas.openxmlformats.org/drawingml/2006/diagram",
                },
                {
                    "name": "extLst",
                    "type": CtOfficeArtExtensionList,
                    "namespace": "http://schemas.openxmlformats.org/drawingml/2006/diagram",
                },
            ),
        },
    )
    name: str = field(
        default="",
        metadata={
            "type": "Attribute",
        },
    )
    axis: list[StAxisType] = field(
        default_factory=lambda: [
            StAxisType.NONE,
        ],
        metadata={
            "type": "Attribute",
            "tokens": True,
        },
    )
    pt_type: list[StElementType] = field(
        default_factory=lambda: [
            StElementType.ALL,
        ],
        metadata={
            "name": "ptType",
            "type": "Attribute",
            "tokens": True,
        },
    )
    hide_last_trans: list[bool] = field(
        default_factory=lambda: [
            True,
        ],
        metadata={
            "name": "hideLastTrans",
            "type": "Attribute",
            "tokens": True,
        },
    )
    st: list[int] = field(
        default_factory=lambda: [
            1,
        ],
        metadata={
            "type": "Attribute",
            "tokens": True,
        },
    )
    cnt: list[int] = field(
        default_factory=lambda: [
            0,
        ],
        metadata={
            "type": "Attribute",
            "tokens": True,
        },
    )
    step: list[int] = field(
        default_factory=lambda: [
            1,
        ],
        metadata={
            "type": "Attribute",
            "tokens": True,
        },
    )
    func: StFunctionType = field(
        metadata={
            "type": "Attribute",
        }
    )
    arg: StFunctionArgument = field(
        default=StFunctionArgument.NONE,
        metadata={
            "type": "Attribute",
        },
    )
    op: StFunctionOperator = field(
        metadata={
            "type": "Attribute",
        }
    )
    val: (
        int
        | bool
        | StDirection1
        | StHierBranchStyle
        | StAnimOneStr
        | StAnimLvlStr
        | StResizeHandlesStr
    ) = field(
        metadata={
            "type": "Attribute",
        }
    )


@dataclass(kw_only=True)
class CtChoose:
    class Meta:
        name = "CT_Choose"

    if_value: list[CtWhen] = field(
        default_factory=list,
        metadata={
            "name": "if",
            "type": "Element",
            "namespace": "http://schemas.openxmlformats.org/drawingml/2006/diagram",
            "min_occurs": 1,
        },
    )
    else_value: CtOtherwise | None = field(
        default=None,
        metadata={
            "name": "else",
            "type": "Element",
            "namespace": "http://schemas.openxmlformats.org/drawingml/2006/diagram",
        },
    )
    name: str = field(
        default="",
        metadata={
            "type": "Attribute",
        },
    )
