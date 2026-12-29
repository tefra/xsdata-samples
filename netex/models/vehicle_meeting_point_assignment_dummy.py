from __future__ import annotations

from dataclasses import dataclass

from .assignment_version_structure import AssignmentVersionStructure

__NAMESPACE__ = "http://www.netex.org.uk/netex"


@dataclass(kw_only=True)
class VehicleMeetingPointAssignmentDummy(AssignmentVersionStructure):
    """
    Dummy Type to work round SG restrictions.
    """

    class Meta:
        name = "VehicleMeetingPointAssignment_Dummy"
        namespace = "http://www.netex.org.uk/netex"
