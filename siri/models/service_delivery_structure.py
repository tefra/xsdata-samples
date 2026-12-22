from __future__ import annotations

from dataclasses import dataclass, field

from siri.models.capability_not_supported_error import (
    CapabilityNotSupportedError,
)
from siri.models.connection_monitoring_distributor_delivery import (
    ConnectionMonitoringDistributorDelivery,
)
from siri.models.connection_monitoring_feeder_delivery import (
    ConnectionMonitoringFeederDelivery,
)
from siri.models.connection_timetable_delivery import (
    ConnectionTimetableDelivery,
)
from siri.models.control_action_delivery import ControlActionDelivery
from siri.models.error_description_structure import ErrorDescriptionStructure
from siri.models.estimated_timetable_delivery import EstimatedTimetableDelivery
from siri.models.facility_monitoring_delivery import FacilityMonitoringDelivery
from siri.models.general_message_delivery import GeneralMessageDelivery
from siri.models.included_situation_exchange_delivery import (
    IncludedSituationExchangeDelivery,
)
from siri.models.other_error import OtherError
from siri.models.producer_response_structure import ProducerResponseStructure
from siri.models.production_timetable_delivery import (
    ProductionTimetableDelivery,
)
from siri.models.situation_exchange_delivery import SituationExchangeDelivery
from siri.models.stop_monitoring_delivery import StopMonitoringDelivery
from siri.models.stop_timetable_delivery import StopTimetableDelivery
from siri.models.vehicle_monitoring_delivery import VehicleMonitoringDelivery

__NAMESPACE__ = "http://www.siri.org.uk/siri"


@dataclass(kw_only=True)
class ServiceDeliveryStructure(ProducerResponseStructure):
    """
    Type for SIRI Service Delivery.

    :ivar status: Whether the complerte request could be processed
        successfully or not. Default is 'true'. If any of the individual
        requests within the delivery failed, should be set to ' false'.
    :ivar error_condition: Description of any error or warning
        conditions that appluy to the overall request. More Specific
        error conditions should be included on each request that fails.
    :ivar contains_all_data_for_new_initial_state: Whether this
        ServiceDelivery contains all data relevant in the context of
        this subscription, or just new updates compared to the last
        delivery. Default is false, i.e. just incremental updates (since
        the incremental updates capability has default true). A
        requirement of the incremental update function is that the data
        producer must establish a proper initial state or baseline for
        each and every data object (e.g. journeys in the context of
        SIRI-ET and SIRI-VM) after a new subscription is established
        with the client/consumer. Use with caution! For each SIRI-
        profile or agreement among participants of a certain SIRI-
        implementation, it should be decided if and how
        ContainsAllDataForNewInitialState is implemented. In the context
        of SIRI-ET, for example, a baseline of a journey is synonymous
        to an EstimatedVehicleJourney message with
        IsCompleteStopSequence equal to 'true'.
    :ivar more_data: Whether there is a further delivery message with
        more current updates that follows this one. Default is 'false'.
    :ivar included_situation_exchange_delivery:
    :ivar production_timetable_delivery:
    :ivar estimated_timetable_delivery:
    :ivar stop_timetable_delivery:
    :ivar stop_monitoring_delivery: Delivery for Stop Event service.
    :ivar vehicle_monitoring_delivery: Delivery for Vehicle Activity
        Service.
    :ivar connection_timetable_delivery:
    :ivar connection_monitoring_feeder_delivery: Delivery for Connection
        Protection Fetcher Service.
    :ivar connection_monitoring_distributor_delivery: Delivery for
        Connection Protection Fetcher Service.
    :ivar general_message_delivery: Delivery for general Message
        service.
    :ivar facility_monitoring_delivery:
    :ivar situation_exchange_delivery:
    :ivar control_action_delivery:
    :ivar srs_name: Default gml coordinate format for eny location
        elements in response; applies if Coordinates element is used to
        specify points. May be overridden on individual points.
    """

    status: bool | None = field(
        default=None,
        metadata={
            "name": "Status",
            "type": "Element",
            "namespace": "http://www.siri.org.uk/siri",
            "empty_value": "true",
        },
    )
    error_condition: ServiceDeliveryStructure.ErrorCondition | None = field(
        default=None,
        metadata={
            "name": "ErrorCondition",
            "type": "Element",
            "namespace": "http://www.siri.org.uk/siri",
        },
    )
    contains_all_data_for_new_initial_state: bool | None = field(
        default=None,
        metadata={
            "name": "ContainsAllDataForNewInitialState",
            "type": "Element",
            "namespace": "http://www.siri.org.uk/siri",
            "empty_value": "false",
        },
    )
    more_data: bool | None = field(
        default=None,
        metadata={
            "name": "MoreData",
            "type": "Element",
            "namespace": "http://www.siri.org.uk/siri",
            "empty_value": "false",
        },
    )
    included_situation_exchange_delivery: list[
        IncludedSituationExchangeDelivery
    ] = field(
        default_factory=list,
        metadata={
            "name": "IncludedSituationExchangeDelivery",
            "type": "Element",
            "namespace": "http://www.siri.org.uk/siri",
        },
    )
    production_timetable_delivery: list[ProductionTimetableDelivery] = field(
        default_factory=list,
        metadata={
            "name": "ProductionTimetableDelivery",
            "type": "Element",
            "namespace": "http://www.siri.org.uk/siri",
        },
    )
    estimated_timetable_delivery: list[EstimatedTimetableDelivery] = field(
        default_factory=list,
        metadata={
            "name": "EstimatedTimetableDelivery",
            "type": "Element",
            "namespace": "http://www.siri.org.uk/siri",
        },
    )
    stop_timetable_delivery: list[StopTimetableDelivery] = field(
        default_factory=list,
        metadata={
            "name": "StopTimetableDelivery",
            "type": "Element",
            "namespace": "http://www.siri.org.uk/siri",
        },
    )
    stop_monitoring_delivery: list[StopMonitoringDelivery] = field(
        default_factory=list,
        metadata={
            "name": "StopMonitoringDelivery",
            "type": "Element",
            "namespace": "http://www.siri.org.uk/siri",
        },
    )
    vehicle_monitoring_delivery: list[VehicleMonitoringDelivery] = field(
        default_factory=list,
        metadata={
            "name": "VehicleMonitoringDelivery",
            "type": "Element",
            "namespace": "http://www.siri.org.uk/siri",
        },
    )
    connection_timetable_delivery: list[ConnectionTimetableDelivery] = field(
        default_factory=list,
        metadata={
            "name": "ConnectionTimetableDelivery",
            "type": "Element",
            "namespace": "http://www.siri.org.uk/siri",
        },
    )
    connection_monitoring_feeder_delivery: list[
        ConnectionMonitoringFeederDelivery
    ] = field(
        default_factory=list,
        metadata={
            "name": "ConnectionMonitoringFeederDelivery",
            "type": "Element",
            "namespace": "http://www.siri.org.uk/siri",
        },
    )
    connection_monitoring_distributor_delivery: list[
        ConnectionMonitoringDistributorDelivery
    ] = field(
        default_factory=list,
        metadata={
            "name": "ConnectionMonitoringDistributorDelivery",
            "type": "Element",
            "namespace": "http://www.siri.org.uk/siri",
        },
    )
    general_message_delivery: list[GeneralMessageDelivery] = field(
        default_factory=list,
        metadata={
            "name": "GeneralMessageDelivery",
            "type": "Element",
            "namespace": "http://www.siri.org.uk/siri",
        },
    )
    facility_monitoring_delivery: list[FacilityMonitoringDelivery] = field(
        default_factory=list,
        metadata={
            "name": "FacilityMonitoringDelivery",
            "type": "Element",
            "namespace": "http://www.siri.org.uk/siri",
        },
    )
    situation_exchange_delivery: list[SituationExchangeDelivery] = field(
        default_factory=list,
        metadata={
            "name": "SituationExchangeDelivery",
            "type": "Element",
            "namespace": "http://www.siri.org.uk/siri",
        },
    )
    control_action_delivery: list[ControlActionDelivery] = field(
        default_factory=list,
        metadata={
            "name": "ControlActionDelivery",
            "type": "Element",
            "namespace": "http://www.siri.org.uk/siri",
        },
    )
    srs_name: str | None = field(
        default=None,
        metadata={
            "name": "srsName",
            "type": "Attribute",
        },
    )

    @dataclass(kw_only=True)
    class ErrorCondition:
        """
        :ivar capability_not_supported_error:
        :ivar other_error:
        :ivar description: Text description of error.
        """

        capability_not_supported_error: CapabilityNotSupportedError | None = (
            field(
                default=None,
                metadata={
                    "name": "CapabilityNotSupportedError",
                    "type": "Element",
                    "namespace": "http://www.siri.org.uk/siri",
                },
            )
        )
        other_error: OtherError | None = field(
            default=None,
            metadata={
                "name": "OtherError",
                "type": "Element",
                "namespace": "http://www.siri.org.uk/siri",
            },
        )
        description: ErrorDescriptionStructure | None = field(
            default=None,
            metadata={
                "name": "Description",
                "type": "Element",
                "namespace": "http://www.siri.org.uk/siri",
            },
        )
