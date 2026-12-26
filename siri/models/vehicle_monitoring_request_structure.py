from __future__ import annotations

from dataclasses import dataclass, field

from siri.models.abstract_functional_service_request_structure import (
    AbstractFunctionalServiceRequestStructure,
)
from siri.models.direction_ref_structure import DirectionRefStructure
from siri.models.extensions_1 import Extensions1
from siri.models.include_translations import IncludeTranslations
from siri.models.line_ref_structure import LineRefStructure
from siri.models.vehicle_monitoring_detail_enumeration import (
    VehicleMonitoringDetailEnumeration,
)
from siri.models.vehicle_monitoring_ref_structure import (
    VehicleMonitoringRefStructure,
)
from siri.models.vehicle_ref_structure import VehicleRefStructure

__NAMESPACE__ = "http://www.siri.org.uk/siri"


@dataclass(kw_only=True)
class VehicleMonitoringRequestStructure(
    AbstractFunctionalServiceRequestStructure
):
    """
    Type for Functional Service Request for Vehicle Monitoring Service.

    :ivar vehicle_monitoring_ref: A predefined scope for making VEHICLE
        requests.
    :ivar vehicle_ref_or_line_ref:
    :ivar direction_ref: Filter the results to include only VEHICLEs
        going to this DIRECTION.
    :ivar language: Preferred languages in which to return text values.
    :ivar include_translations:
    :ivar maximum_vehicles: The maximum number of MONITORED VEHICLE
        JOURNEYs to include in a given delivery. The most recent n
        Events within the look ahead window are included.
    :ivar vehicle_monitoring_detail_level: Level of detail to include in
        response.
    :ivar maximum_number_of_calls: If calls are to be returned, maximum
        number of calls to include in response. If absent, exclude all
        calls. (since SIRI 2.0).
    :ivar include_situations: Whether any related Situations should be
        included in the ServiceDelivery. Default is 'false'. (since SIRI
        2.0)
    :ivar extensions:
    :ivar version: Version number of request. Fixed
    """

    vehicle_monitoring_ref: VehicleMonitoringRefStructure | None = field(
        default=None,
        metadata={
            "name": "VehicleMonitoringRef",
            "type": "Element",
            "namespace": "http://www.siri.org.uk/siri",
        },
    )
    vehicle_ref_or_line_ref: VehicleRefStructure | LineRefStructure | None = (
        field(
            default=None,
            metadata={
                "type": "Elements",
                "choices": (
                    {
                        "name": "VehicleRef",
                        "type": VehicleRefStructure,
                        "namespace": "http://www.siri.org.uk/siri",
                    },
                    {
                        "name": "LineRef",
                        "type": LineRefStructure,
                        "namespace": "http://www.siri.org.uk/siri",
                    },
                ),
            },
        )
    )
    direction_ref: DirectionRefStructure | None = field(
        default=None,
        metadata={
            "name": "DirectionRef",
            "type": "Element",
            "namespace": "http://www.siri.org.uk/siri",
        },
    )
    language: list[str] = field(
        default_factory=list,
        metadata={
            "name": "Language",
            "type": "Element",
            "namespace": "http://www.siri.org.uk/siri",
            "empty_value": "en",
        },
    )
    include_translations: IncludeTranslations | None = field(
        default=None,
        metadata={
            "name": "IncludeTranslations",
            "type": "Element",
            "namespace": "http://www.siri.org.uk/siri",
        },
    )
    maximum_vehicles: int | None = field(
        default=None,
        metadata={
            "name": "MaximumVehicles",
            "type": "Element",
            "namespace": "http://www.siri.org.uk/siri",
        },
    )
    vehicle_monitoring_detail_level: (
        VehicleMonitoringDetailEnumeration | None
    ) = field(
        default=None,
        metadata={
            "name": "VehicleMonitoringDetailLevel",
            "type": "Element",
            "namespace": "http://www.siri.org.uk/siri",
        },
    )
    maximum_number_of_calls: (
        VehicleMonitoringRequestStructure.MaximumNumberOfCalls | None
    ) = field(
        default=None,
        metadata={
            "name": "MaximumNumberOfCalls",
            "type": "Element",
            "namespace": "http://www.siri.org.uk/siri",
        },
    )
    include_situations: bool | None = field(
        default=None,
        metadata={
            "name": "IncludeSituations",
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
    version: str = field(
        default="2.3",
        metadata={
            "type": "Attribute",
        },
    )

    @dataclass(kw_only=True)
    class MaximumNumberOfCalls:
        """
        :ivar previous: Maximum number of previous calls to include.
            Only applies if VehicleMonitoringDetailLevel of Calls
            specified. Zero for none. If VehicleMonitoringDetailLevel of
            Calls specified but MaximumNumberOfCalls.Previous absent,
            include all previous calls. (since SIRI 2.0).
        :ivar onwards: Maximum number of onwards calls to include. Zero
            for none. Only applies if VehicleMonitoringDetailLevel of
            'calls' specified. Zero for none. If
            VehicleMonitoringDetailLevel calls specified but
            MaximumNumberOfCalls.Onwards absent, include all onwards
            calls. (since SIRI 2.0).
        """

        previous: int | None = field(
            default=None,
            metadata={
                "name": "Previous",
                "type": "Element",
                "namespace": "http://www.siri.org.uk/siri",
            },
        )
        onwards: int | None = field(
            default=None,
            metadata={
                "name": "Onwards",
                "type": "Element",
                "namespace": "http://www.siri.org.uk/siri",
            },
        )
