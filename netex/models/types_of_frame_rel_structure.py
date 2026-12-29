from __future__ import annotations

from collections.abc import Sequence
from dataclasses import dataclass, field
from typing import ForwardRef

from .class_ref_structure import ClassRefStructure
from .classes_in_repository_rel_structure import (
    ClassesInRepositoryRelStructure,
)
from .layer_ref import LayerRef
from .modification_set_enumeration import ModificationSetEnumeration
from .one_to_many_relationship_structure import OneToManyRelationshipStructure
from .type_of_entity_refs_rel_structure import TypeOfEntityRefsRelStructure
from .type_of_entity_version_structure import TypeOfEntityVersionStructure
from .type_of_frame_ref import TypeOfFrameRef
from .type_of_validity_ref import TypeOfValidityRef

__NAMESPACE__ = "http://www.netex.org.uk/netex"


@dataclass(kw_only=True)
class TypesOfFrameRelStructure(OneToManyRelationshipStructure):
    """
    A collection of one or more TYPEs OF VERSION FRAME.
    """

    class Meta:
        name = "typesOfFrame_RelStructure"

    type_of_frame_ref_or_type_of_frame: Sequence[
        TypeOfFrameRef | TypeOfFrame
    ] = field(
        default_factory=list,
        metadata={
            "type": "Elements",
            "choices": (
                {
                    "name": "TypeOfFrameRef",
                    "type": TypeOfFrameRef,
                    "namespace": "http://www.netex.org.uk/netex",
                },
                {
                    "name": "TypeOfFrame",
                    "type": ForwardRef("TypeOfFrame"),
                    "namespace": "http://www.netex.org.uk/netex",
                },
            ),
            "min_occurs": 1,
        },
    )


@dataclass(kw_only=True)
class TypeOfFrameValueStructure(TypeOfEntityVersionStructure):
    """
    Type for a TYPE OF VERSION FRAME.

    Attributes:
        type_of_validity_ref:
        frame_class_ref: Class of VERSION FRAME to contain classes.
        classes: Classes that should be present in FRAME.
        types_of_entity: TYPES OF ENTITY to include in frame.
        includes: Types of frame included in frame.
        locating_system_ref: Required spatial coordinate system
            (srsName). E.g. WGS84 Value to use for location elements
            using coordinates if not specified on individual elements.
        modification_set: Whether contained elements must be whole set
            or can be just a Delta.
        layer_ref:
    """

    class Meta:
        name = "TypeOfFrame_ValueStructure"

    type_of_validity_ref: TypeOfValidityRef | None = field(
        default=None,
        metadata={
            "name": "TypeOfValidityRef",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
        },
    )
    frame_class_ref: ClassRefStructure | None = field(
        default=None,
        metadata={
            "name": "FrameClassRef",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
        },
    )
    classes: ClassesInRepositoryRelStructure | None = field(
        default=None,
        metadata={
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
        },
    )
    types_of_entity: TypeOfEntityRefsRelStructure | None = field(
        default=None,
        metadata={
            "name": "typesOfEntity",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
        },
    )
    includes: TypesOfFrameRelStructure | None = field(
        default=None,
        metadata={
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
        },
    )
    locating_system_ref: str | None = field(
        default=None,
        metadata={
            "name": "LocatingSystemRef",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
        },
    )
    modification_set: ModificationSetEnumeration | None = field(
        default=None,
        metadata={
            "name": "ModificationSet",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
        },
    )
    layer_ref: LayerRef | None = field(
        default=None,
        metadata={
            "name": "LayerRef",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
        },
    )


@dataclass(kw_only=True)
class TypeOfFrame(TypeOfFrameValueStructure):
    """
    Classification of TYPE OF VERSION FRAME.

    Attributes:
        id: Reference to a TYPE OF FRAME.
    """

    class Meta:
        namespace = "http://www.netex.org.uk/netex"

    id: str = field(
        metadata={
            "type": "Attribute",
        }
    )
