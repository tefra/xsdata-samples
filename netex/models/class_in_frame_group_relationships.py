from __future__ import annotations

from collections.abc import Sequence
from dataclasses import dataclass, field

from .class_relationship_in_frame import ClassRelationshipInFrame

__NAMESPACE__ = "http://www.netex.org.uk/netex"


@dataclass(kw_only=True)
class ClassInFrameGroupRelationships:
    """
    Attributes:
        class_relationship_in_frame: Attribute of Class of ENTITY. This
            is a metaclass that allows services to specify whether an
            attribute for a class must be present in a given frame.
    """

    class Meta:
        global_type = False

    class_relationship_in_frame: Sequence[ClassRelationshipInFrame] = field(
        default_factory=list,
        metadata={
            "name": "ClassRelationshipInFrame",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
            "min_occurs": 1,
        },
    )
