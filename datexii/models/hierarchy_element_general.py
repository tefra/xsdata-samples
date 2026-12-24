from __future__ import annotations

from dataclasses import dataclass, field

from datexii.models.extension_type import ExtensionType
from datexii.models.facility_1 import Facility1
from datexii.models.facility_object_versioned_reference_3 import (
    FacilityObjectVersionedReference3,
)
from datexii.models.hierarchy_element_type_enum_2 import (
    HierarchyElementTypeEnum2,
)
from datexii.models.occupancy_level import OccupancyLevel
from datexii.models.operator_defined_place import OperatorDefinedPlace
from datexii.models.operator_defined_place_versioned_reference import (
    OperatorDefinedPlaceVersionedReference,
)
from datexii.models.responsibility_role_assignment import (
    ResponsibilityRoleAssignment,
)
from datexii.models.supply import Supply

__NAMESPACE__ = "http://datex2.eu/schema/3/parking"


@dataclass(kw_only=True)
class HierarchyElementGeneral(Facility1):
    layer: int = field(
        metadata={
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/parking",
        }
    )
    type_value: HierarchyElementTypeEnum2 = field(
        metadata={
            "name": "type",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/parking",
        }
    )
    parent_id: FacilityObjectVersionedReference3 | None = field(
        default=None,
        metadata={
            "name": "parentId",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/parking",
        },
    )
    child_id: list[FacilityObjectVersionedReference3] = field(
        default_factory=list,
        metadata={
            "name": "childId",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/parking",
        },
    )
    operator_defined_reference: (
        OperatorDefinedPlaceVersionedReference | None
    ) = field(
        default=None,
        metadata={
            "name": "operatorDefinedReference",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/parking",
        },
    )
    occupancy_level: OccupancyLevel | None = field(
        default=None,
        metadata={
            "name": "occupancyLevel",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/parking",
        },
    )
    operator_defined_place: list[OperatorDefinedPlace] = field(
        default_factory=list,
        metadata={
            "name": "operatorDefinedPlace",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/parking",
        },
    )
    responsibility_role_assignment: list[ResponsibilityRoleAssignment] = field(
        default_factory=list,
        metadata={
            "name": "responsibilityRoleAssignment",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/parking",
        },
    )
    supply: Supply | None = field(
        default=None,
        metadata={
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/parking",
        },
    )
    hierarchy_element_general_extension: ExtensionType | None = field(
        default=None,
        metadata={
            "name": "_hierarchyElementGeneralExtension",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/parking",
        },
    )
