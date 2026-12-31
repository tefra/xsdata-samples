from __future__ import annotations

from dataclasses import dataclass, field

from .bounding_box_structure_2 import BoundingBoxStructure2
from .layer_ref import LayerRef
from .object_by_value_group_object_references import (
    ObjectByValueGroupObjectReferences,
)

__NAMESPACE__ = "http://www.netex.org.uk/netex"


@dataclass(kw_only=True)
class ObjectFilterByValueStructure:
    """
    Specifies values to filter by reference value, rather than frame.

    Attributes:
        layer_ref:
        bounding_box: Area containing objects to be returned.
        object_references: Specifies objects to return Use REF with
            specific value to identify an object. Use REF with blank
            value to specify all object of the object type.
    """

    layer_ref: LayerRef | None = field(
        default=None,
        metadata={
            "name": "LayerRef",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
        },
    )
    bounding_box: BoundingBoxStructure2 | None = field(
        default=None,
        metadata={
            "name": "BoundingBox",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
        },
    )
    object_references: ObjectByValueGroupObjectReferences | None = field(
        default=None,
        metadata={
            "name": "objectReferences",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
        },
    )
