from __future__ import annotations

from dataclasses import dataclass, field

from ooxml.models.ct_office_art_extension_list import CtOfficeArtExtensionList
from ooxml.models.st_bool_operator import StBoolOperator
from ooxml.models.st_constraint_relationship import StConstraintRelationship
from ooxml.models.st_constraint_type import StConstraintType
from ooxml.models.st_element_type import StElementType

__NAMESPACE__ = "http://schemas.openxmlformats.org/drawingml/2006/diagram"


@dataclass(kw_only=True)
class CtConstraint:
    class Meta:
        name = "CT_Constraint"

    ext_lst: CtOfficeArtExtensionList | None = field(
        default=None,
        metadata={
            "name": "extLst",
            "type": "Element",
            "namespace": "http://schemas.openxmlformats.org/drawingml/2006/diagram",
        },
    )
    type_value: StConstraintType = field(
        metadata={
            "name": "type",
            "type": "Attribute",
        }
    )
    for_value: StConstraintRelationship = field(
        default=StConstraintRelationship.SELF,
        metadata={
            "name": "for",
            "type": "Attribute",
        },
    )
    for_name: str = field(
        default="",
        metadata={
            "name": "forName",
            "type": "Attribute",
        },
    )
    pt_type: StElementType = field(
        default=StElementType.ALL,
        metadata={
            "name": "ptType",
            "type": "Attribute",
        },
    )
    ref_type: StConstraintType = field(
        default=StConstraintType.NONE,
        metadata={
            "name": "refType",
            "type": "Attribute",
        },
    )
    ref_for: StConstraintRelationship = field(
        default=StConstraintRelationship.SELF,
        metadata={
            "name": "refFor",
            "type": "Attribute",
        },
    )
    ref_for_name: str = field(
        default="",
        metadata={
            "name": "refForName",
            "type": "Attribute",
        },
    )
    ref_pt_type: StElementType = field(
        default=StElementType.ALL,
        metadata={
            "name": "refPtType",
            "type": "Attribute",
        },
    )
    op: StBoolOperator = field(
        default=StBoolOperator.NONE,
        metadata={
            "type": "Attribute",
        },
    )
    val: float = field(
        default=0.0,
        metadata={
            "type": "Attribute",
        },
    )
    fact: float = field(
        default=1.0,
        metadata={
            "type": "Attribute",
        },
    )
