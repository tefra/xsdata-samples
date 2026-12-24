from __future__ import annotations

from dataclasses import dataclass, field

from datexii.models.assigned_right_time_relative import (
    AssignedRightTimeRelative,
)
from datexii.models.extension_type import ExtensionType
from datexii.models.right_specification_versioned_reference import (
    RightSpecificationVersionedReference,
)

__NAMESPACE__ = "http://datex2.eu/schema/3/afirFacilities"


@dataclass(kw_only=True)
class LinkedRightSpecification:
    qualifying_right_spec: RightSpecificationVersionedReference | None = field(
        default=None,
        metadata={
            "name": "qualifyingRightSpec",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/afirFacilities",
        },
    )
    assigned_right_time_relative: AssignedRightTimeRelative | None = field(
        default=None,
        metadata={
            "name": "assignedRightTimeRelative",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/afirFacilities",
        },
    )
    linked_right_specification_extension: ExtensionType | None = field(
        default=None,
        metadata={
            "name": "_linkedRightSpecificationExtension",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/afirFacilities",
        },
    )
