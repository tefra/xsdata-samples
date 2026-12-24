from __future__ import annotations

from dataclasses import dataclass, field

from aixm.models.abstract_aixmproperty_type import AbstractAixmpropertyType
from aixm.models.aircraft_stand_contamination import AircraftStandContamination
from aixm.models.airport_heliport_contamination import (
    AirportHeliportContamination,
)
from aixm.models.apron_contamination import ApronContamination
from aixm.models.runway_contamination import RunwayContamination
from aixm.models.runway_section_contamination import RunwaySectionContamination
from aixm.models.taxiway_contamination import TaxiwayContamination
from aixm.models.touch_down_lift_off_contamination import (
    TouchDownLiftOffContamination,
)

__NAMESPACE__ = "http://www.aixm.aero/schema/5.1.1"


@dataclass(kw_only=True)
class SurfaceContaminationPropertyType(AbstractAixmpropertyType):
    choice: (
        TouchDownLiftOffContamination
        | TaxiwayContamination
        | RunwaySectionContamination
        | RunwayContamination
        | ApronContamination
        | AirportHeliportContamination
        | AircraftStandContamination
        | None
    ) = field(
        default=None,
        metadata={
            "type": "Elements",
            "choices": (
                {
                    "name": "TouchDownLiftOffContamination",
                    "type": TouchDownLiftOffContamination,
                    "namespace": "http://www.aixm.aero/schema/5.1.1",
                },
                {
                    "name": "TaxiwayContamination",
                    "type": TaxiwayContamination,
                    "namespace": "http://www.aixm.aero/schema/5.1.1",
                },
                {
                    "name": "RunwaySectionContamination",
                    "type": RunwaySectionContamination,
                    "namespace": "http://www.aixm.aero/schema/5.1.1",
                },
                {
                    "name": "RunwayContamination",
                    "type": RunwayContamination,
                    "namespace": "http://www.aixm.aero/schema/5.1.1",
                },
                {
                    "name": "ApronContamination",
                    "type": ApronContamination,
                    "namespace": "http://www.aixm.aero/schema/5.1.1",
                },
                {
                    "name": "AirportHeliportContamination",
                    "type": AirportHeliportContamination,
                    "namespace": "http://www.aixm.aero/schema/5.1.1",
                },
                {
                    "name": "AircraftStandContamination",
                    "type": AircraftStandContamination,
                    "namespace": "http://www.aixm.aero/schema/5.1.1",
                },
            ),
        },
    )
