from __future__ import annotations

from dataclasses import dataclass, field

from siri.models.facility_ref import FacilityRef
from siri.models.facility_structure import FacilityStructure
from siri.models.vehicle_feature import VehicleFeature

__NAMESPACE__ = "http://www.siri.org.uk/siri"


@dataclass(kw_only=True)
class VehicleTypeGroupFacilities:
    class Meta:
        global_type = False

    vehicle_feature_or_facility_or_facility_ref: list[
        VehicleFeature | FacilityStructure | FacilityRef
    ] = field(
        default_factory=list,
        metadata={
            "type": "Elements",
            "choices": (
                {
                    "name": "VehicleFeature",
                    "type": VehicleFeature,
                    "namespace": "http://www.siri.org.uk/siri",
                },
                {
                    "name": "Facility",
                    "type": FacilityStructure,
                    "namespace": "http://www.siri.org.uk/siri",
                },
                {
                    "name": "FacilityRef",
                    "type": FacilityRef,
                    "namespace": "http://www.siri.org.uk/siri",
                },
            ),
            "min_occurs": 1,
        },
    )
