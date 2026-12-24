from __future__ import annotations

from dataclasses import dataclass, field

from datexii.models.extension_type import ExtensionType

__NAMESPACE__ = "http://datex2.eu/schema/3/afirFacilities"


@dataclass(kw_only=True)
class AssignedRightTimeRelative:
    assigned_right_time_relative_extension: ExtensionType | None = field(
        default=None,
        metadata={
            "name": "_assignedRightTimeRelativeExtension",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/afirFacilities",
        },
    )
