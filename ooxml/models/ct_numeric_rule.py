from __future__ import annotations

from dataclasses import dataclass, field

from ooxml.models.ct_office_art_extension_list import CtOfficeArtExtensionList
from ooxml.models.st_constraint_relationship import StConstraintRelationship
from ooxml.models.st_constraint_type import StConstraintType
from ooxml.models.st_element_type import StElementType

__NAMESPACE__ = "http://schemas.openxmlformats.org/drawingml/2006/diagram"


@dataclass(kw_only=True)
class CtNumericRule:
    class Meta:
        name = "CT_NumericRule"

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
    val: float = field(
        default=float("nan"),
        metadata={
            "type": "Attribute",
        },
    )
    fact: float = field(
        default=float("nan"),
        metadata={
            "type": "Attribute",
        },
    )
    max: float = field(
        default=float("nan"),
        metadata={
            "type": "Attribute",
        },
    )
