from __future__ import annotations

from dataclasses import dataclass, field

from siri.models.framed_vehicle_journey_ref_structure import (
    FramedVehicleJourneyRefStructure,
)
from siri.models.type_of_activated_journey_enumeration import (
    TypeOfActivatedJourneyEnumeration,
)

__NAMESPACE__ = "http://www.siri.org.uk/siri"


@dataclass(kw_only=True)
class FlexibleJourneyActivation:
    """
    To revoke this operation use JourneyCancellation.
    """

    dated_vehicle_journey_ref: FramedVehicleJourneyRefStructure = field(
        metadata={
            "name": "DatedVehicleJourneyRef",
            "type": "Element",
            "namespace": "http://www.siri.org.uk/siri",
        }
    )
    type_of_activated_journey: TypeOfActivatedJourneyEnumeration | None = (
        field(
            default=None,
            metadata={
                "name": "TypeOfActivatedJourney",
                "type": "Element",
                "namespace": "http://www.siri.org.uk/siri",
            },
        )
    )
