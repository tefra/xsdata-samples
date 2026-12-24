from __future__ import annotations

from dataclasses import dataclass, field

from datexii.models.delays import Delays
from datexii.models.extension_type import ExtensionType
from datexii.models.vehicle_characteristics import VehicleCharacteristics

__NAMESPACE__ = "http://datex2.eu/schema/3/urbanExtensions"


@dataclass(kw_only=True)
class ClassifiedDelay:
    delays: Delays = field(
        metadata={
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/urbanExtensions",
        }
    )
    vehicle_characteristics: VehicleCharacteristics = field(
        metadata={
            "name": "vehicleCharacteristics",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/urbanExtensions",
        }
    )
    classified_delay_extension: ExtensionType | None = field(
        default=None,
        metadata={
            "name": "_classifiedDelayExtension",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/urbanExtensions",
        },
    )
