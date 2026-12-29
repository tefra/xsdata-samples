from __future__ import annotations

from dataclasses import dataclass, field

from .activated_equipment_ref_structure import ActivatedEquipmentRefStructure
from .activation_link_ref_structure import ActivationLinkRefStructure
from .activation_point_ref_structure import ActivationPointRefStructure
from .assignment_version_structure import AssignmentVersionStructure

__NAMESPACE__ = "http://www.netex.org.uk/netex"


@dataclass(kw_only=True)
class ActivationAssignmentVersionStructure(AssignmentVersionStructure):
    """
    Type for an ACTIVATION ASSIGNMENT.

    Attributes:
        equipment_ref: ACTIVATED EQUIPMENT for which this is the
            assignment - may be omitted if given by context.
        link_ref: ACTIVATION LINK for assignment.
        point_ref: ACTIVATION POINT for assignment.
    """

    class Meta:
        name = "ActivationAssignment_VersionStructure"

    equipment_ref: ActivatedEquipmentRefStructure | None = field(
        default=None,
        metadata={
            "name": "EquipmentRef",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
        },
    )
    link_ref: ActivationLinkRefStructure | None = field(
        default=None,
        metadata={
            "name": "LinkRef",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
        },
    )
    point_ref: ActivationPointRefStructure | None = field(
        default=None,
        metadata={
            "name": "PointRef",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
        },
    )
