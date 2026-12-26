from __future__ import annotations

from dataclasses import dataclass, field

from siri.models.extensions_1 import Extensions1
from siri.models.facility_ref import FacilityRef
from siri.models.facility_status_structure import FacilityStatusStructure
from siri.models.facility_structure import FacilityStructure
from siri.models.half_open_timestamp_output_range_structure import (
    HalfOpenTimestampOutputRangeStructure,
)
from siri.models.location_structure import LocationStructure
from siri.models.monitored_counting_structure import MonitoredCountingStructure
from siri.models.monitoring_information_structure import (
    MonitoringInformationStructure,
)
from siri.models.remedy_structure import RemedyStructure
from siri.models.situation_ref import SituationRef

__NAMESPACE__ = "http://www.siri.org.uk/siri"


@dataclass(kw_only=True)
class FacilityConditionStructure:
    """
    Description of any change concerning a MONITORED FACILITY New structure
    defined in SIRI XSD 1.1 for Facilities Management.

    :ivar facility_or_facility_ref:
    :ivar facility_status: Status of Facility.
    :ivar monitored_counting:
    :ivar facility_updated_position: New position of the Facility
        referenced by the FacilityRef or described in the
        FacilityStructure
    :ivar situation_ref:
    :ivar remedy: Setup action to remedy the change of the facility
        status (if partially or totally anavailable)
    :ivar monitoring_info: Description of the mechanism used to monitor
        the change of the facility status.
    :ivar validity_period: Period (duration) of the status change for
        the facility.
    :ivar extensions:
    """

    facility_or_facility_ref: FacilityStructure | FacilityRef = field(
        metadata={
            "type": "Elements",
            "choices": (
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
        }
    )
    facility_status: FacilityStatusStructure = field(
        metadata={
            "name": "FacilityStatus",
            "type": "Element",
            "namespace": "http://www.siri.org.uk/siri",
        }
    )
    monitored_counting: list[MonitoredCountingStructure] = field(
        default_factory=list,
        metadata={
            "name": "MonitoredCounting",
            "type": "Element",
            "namespace": "http://www.siri.org.uk/siri",
        },
    )
    facility_updated_position: LocationStructure | None = field(
        default=None,
        metadata={
            "name": "FacilityUpdatedPosition",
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
    remedy: RemedyStructure | None = field(
        default=None,
        metadata={
            "name": "Remedy",
            "type": "Element",
            "namespace": "http://www.siri.org.uk/siri",
        },
    )
    monitoring_info: MonitoringInformationStructure | None = field(
        default=None,
        metadata={
            "name": "MonitoringInfo",
            "type": "Element",
            "namespace": "http://www.siri.org.uk/siri",
        },
    )
    validity_period: HalfOpenTimestampOutputRangeStructure | None = field(
        default=None,
        metadata={
            "name": "ValidityPeriod",
            "type": "Element",
            "namespace": "http://www.siri.org.uk/siri",
        },
    )
    extensions: Extensions1 | None = field(
        default=None,
        metadata={
            "name": "Extensions",
            "type": "Element",
            "namespace": "http://www.siri.org.uk/siri",
        },
    )
