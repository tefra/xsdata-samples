from __future__ import annotations

from collections.abc import Sequence
from dataclasses import dataclass, field

from .class_in_frame import ClassInFrame
from .class_in_frame_ref import ClassInFrameRef
from .one_to_many_relationship_structure import OneToManyRelationshipStructure

__NAMESPACE__ = "http://www.netex.org.uk/netex"


@dataclass(kw_only=True)
class ClassesInRepositoryRelStructure(OneToManyRelationshipStructure):
    """
    Type for a list of Class Filter references.
    """

    class Meta:
        name = "classesInRepository_RelStructure"

    class_in_frame_ref_or_class_in_frame: Sequence[
        ClassInFrameRef | ClassInFrame
    ] = field(
        default_factory=list,
        metadata={
            "type": "Elements",
            "choices": (
                {
                    "name": "ClassInFrameRef",
                    "type": ClassInFrameRef,
                    "namespace": "http://www.netex.org.uk/netex",
                },
                {
                    "name": "ClassInFrame",
                    "type": ClassInFrame,
                    "namespace": "http://www.netex.org.uk/netex",
                },
            ),
            "min_occurs": 1,
        },
    )
