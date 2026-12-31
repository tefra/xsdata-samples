from __future__ import annotations

from dataclasses import dataclass, field

from .class_in_frame_group_attributes import ClassInFrameGroupAttributes
from .class_in_frame_group_relationships import ClassInFrameGroupRelationships
from .class_ref_type_enumeration import ClassRefTypeEnumeration
from .mandatory_enumeration import MandatoryEnumeration
from .name_of_class import NameOfClass
from .type_of_frame_ref import TypeOfFrameRef

__NAMESPACE__ = "http://www.netex.org.uk/netex"


@dataclass(kw_only=True)
class ClassInFrameStructure:
    """
    Type for CLASS IN FRAME.

    Attributes:
        class_ref_type: Nature of reference: Members | Member References
            | All.
        type_of_frame_ref: Type of Frame containing Class.
        mandatory: Whether element is required, optional or not allowed.
        attributes: Requirements for attributes in class.
        relationships: Requirements for attributes in class.
        name_of_class: Name of ENTITY CLASS i.e. TYPE.
    """

    class_ref_type: ClassRefTypeEnumeration | None = field(
        default=None,
        metadata={
            "name": "ClassRefType",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
            "empty_value": "members",
        },
    )
    type_of_frame_ref: TypeOfFrameRef | None = field(
        default=None,
        metadata={
            "name": "TypeOfFrameRef",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
        },
    )
    mandatory: MandatoryEnumeration | None = field(
        default=None,
        metadata={
            "name": "Mandatory",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
            "empty_value": "optional",
        },
    )
    attributes: ClassInFrameGroupAttributes | None = field(
        default=None,
        metadata={
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
        },
    )
    relationships: ClassInFrameGroupRelationships | None = field(
        default=None,
        metadata={
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
        },
    )
    name_of_class: NameOfClass | None = field(
        default=None,
        metadata={
            "name": "nameOfClass",
            "type": "Attribute",
        },
    )
