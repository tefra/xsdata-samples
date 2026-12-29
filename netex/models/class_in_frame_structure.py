from __future__ import annotations

from collections.abc import Sequence
from dataclasses import dataclass, field

from .class_attribute_in_frame import ClassAttributeInFrame
from .class_ref_type_enumeration import ClassRefTypeEnumeration
from .class_relationship_in_frame import ClassRelationshipInFrame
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
    attributes: ClassInFrameStructure.Attributes | None = field(
        default=None,
        metadata={
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
        },
    )
    relationships: ClassInFrameStructure.Relationships | None = field(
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

    @dataclass(kw_only=True)
    class Attributes:
        """
        Attributes:
            class_attribute_in_frame: Attribute of Class of ENTITY. This
                is a metaclass that allows services to specify whether
                an attribute for a class must be present in a given
                frame.
        """

        class_attribute_in_frame: Sequence[ClassAttributeInFrame] = field(
            default_factory=list,
            metadata={
                "name": "ClassAttributeInFrame",
                "type": "Element",
                "namespace": "http://www.netex.org.uk/netex",
                "min_occurs": 1,
            },
        )

    @dataclass(kw_only=True)
    class Relationships:
        """
        Attributes:
            class_relationship_in_frame: Attribute of Class of ENTITY.
                This is a metaclass that allows services to specify
                whether an attribute for a class must be present in a
                given frame.
        """

        class_relationship_in_frame: Sequence[ClassRelationshipInFrame] = (
            field(
                default_factory=list,
                metadata={
                    "name": "ClassRelationshipInFrame",
                    "type": "Element",
                    "namespace": "http://www.netex.org.uk/netex",
                    "min_occurs": 1,
                },
            )
        )
