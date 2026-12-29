from __future__ import annotations

from dataclasses import dataclass, field

from .name_of_class_type_of_notice_ref_structure_type import (
    NameOfClassTypeOfNoticeRefStructureType,
)
from .type_of_value_ref_structure import TypeOfValueRefStructure

__NAMESPACE__ = "http://www.netex.org.uk/netex"


@dataclass(kw_only=True)
class TypeOfNoticeRefStructure(TypeOfValueRefStructure):
    """
    Type for a reference to a TYPE OF NOTICE.

    Attributes:
        name_of_ref_class: Automatic reference class for
            TypeOfNoticeRefStructure
    """

    name_of_ref_class: NameOfClassTypeOfNoticeRefStructureType = field(
        default=NameOfClassTypeOfNoticeRefStructureType.TYPE_OF_NOTICE,
        metadata={
            "name": "nameOfRefClass",
            "type": "Attribute",
        },
    )
