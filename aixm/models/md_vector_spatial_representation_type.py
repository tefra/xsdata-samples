from __future__ import annotations

from dataclasses import dataclass, field

from aixm.models.abstract_md_spatial_representation_type import (
    AbstractMdSpatialRepresentationType,
)
from aixm.models.md_geometric_objects_property_type import (
    MdGeometricObjectsPropertyType,
)
from aixm.models.md_topology_level_code_property_type import (
    MdTopologyLevelCodePropertyType,
)

__NAMESPACE__ = "http://www.isotc211.org/2005/gmd"


@dataclass(kw_only=True)
class MdVectorSpatialRepresentationType(AbstractMdSpatialRepresentationType):
    """
    Information about the vector spatial objects in the dataset.
    """

    class Meta:
        name = "MD_VectorSpatialRepresentation_Type"

    topology_level: MdTopologyLevelCodePropertyType | None = field(
        default=None,
        metadata={
            "name": "topologyLevel",
            "type": "Element",
            "namespace": "http://www.isotc211.org/2005/gmd",
        },
    )
    geometric_objects: list[MdGeometricObjectsPropertyType] = field(
        default_factory=list,
        metadata={
            "name": "geometricObjects",
            "type": "Element",
            "namespace": "http://www.isotc211.org/2005/gmd",
        },
    )
