from __future__ import annotations

from dataclasses import dataclass, field

from .activation_assignments_rel_structure import (
    ActivationAssignmentsRelStructure,
)
from .equipment_version_structure import EquipmentVersionStructure
from .traffic_control_point_ref import TrafficControlPointRef
from .type_of_activation_ref import TypeOfActivationRef

__NAMESPACE__ = "http://www.netex.org.uk/netex"


@dataclass(kw_only=True)
class ActivatedEquipmentVersionStructure(EquipmentVersionStructure):
    """
    Type for an ACTIVATED EQUIPMENT.

    Attributes:
        traffic_control_point_ref:
        type_of_activation_ref:
        assignments: assignments of ACTIVATED EQUIPMENT.
    """

    class Meta:
        name = "ActivatedEquipment_VersionStructure"

    traffic_control_point_ref: TrafficControlPointRef | None = field(
        default=None,
        metadata={
            "name": "TrafficControlPointRef",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
        },
    )
    type_of_activation_ref: TypeOfActivationRef | None = field(
        default=None,
        metadata={
            "name": "TypeOfActivationRef",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
        },
    )
    assignments: ActivationAssignmentsRelStructure | None = field(
        default=None,
        metadata={
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
        },
    )
