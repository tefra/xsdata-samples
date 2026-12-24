from __future__ import annotations

from dataclasses import dataclass

from .assignment_version_structure import AssignmentVersionStructure

__NAMESPACE__ = "http://www.netex.org.uk/netex"


@dataclass(kw_only=True)
class VehicleServicePlaceAssignmentVersionStructure(
    AssignmentVersionStructure
):
    class Meta:
        name = "VehicleServicePlaceAssignment_VersionStructure"
