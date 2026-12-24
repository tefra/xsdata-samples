from __future__ import annotations

from dataclasses import dataclass, field

from .template_vehicle_journey_version_structure import (
    TemplateVehicleJourneyVersionStructure,
)

__NAMESPACE__ = "http://www.netex.org.uk/netex"


@dataclass(kw_only=True)
class TemplateVehicleJourney(TemplateVehicleJourneyVersionStructure):
    class Meta:
        namespace = "http://www.netex.org.uk/netex"

    id: str = field(
        metadata={
            "type": "Attribute",
        }
    )
