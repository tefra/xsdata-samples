from __future__ import annotations

from dataclasses import dataclass, field

from siri.models.equipment_availability_structure import (
    EquipmentAvailabilityStructure,
)
from siri.models.mobility_disruption_structure import (
    MobilityDisruptionStructure,
)
from siri.models.situation_ref import SituationRef

__NAMESPACE__ = "http://www.siri.org.uk/siri"


@dataclass(kw_only=True)
class FacilityChangeStructure:
    """
    Type for change to equipment availability.

    Basic structure defined in the first 1.0 SIRI XSd.

    :ivar equipment_availability: Availability change for Equipment
        item.
    :ivar situation_ref:
    :ivar mobility_disruption: Effect of change on impaired access
        users.
    """

    equipment_availability: EquipmentAvailabilityStructure | None = field(
        default=None,
        metadata={
            "name": "EquipmentAvailability",
            "type": "Element",
            "namespace": "http://www.siri.org.uk/siri",
        },
    )
    situation_ref: SituationRef | None = field(
        default=None,
        metadata={
            "name": "SituationRef",
            "type": "Element",
            "namespace": "http://www.siri.org.uk/siri",
        },
    )
    mobility_disruption: MobilityDisruptionStructure | None = field(
        default=None,
        metadata={
            "name": "MobilityDisruption",
            "type": "Element",
            "namespace": "http://www.siri.org.uk/siri",
        },
    )
