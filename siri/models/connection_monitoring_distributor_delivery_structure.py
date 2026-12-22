from __future__ import annotations

from dataclasses import dataclass, field

from siri.models.abstract_service_delivery_structure import (
    AbstractServiceDeliveryStructure,
)
from siri.models.distributor_departure_cancellation_structure import (
    DistributorDepartureCancellationStructure,
)
from siri.models.extensions_1 import Extensions1
from siri.models.stopping_position_changed_departure_structure import (
    StoppingPositionChangedDepartureStructure,
)
from siri.models.wait_prolonged_departure_structure import (
    WaitProlongedDepartureStructure,
)

__NAMESPACE__ = "http://www.siri.org.uk/siri"


@dataclass(kw_only=True)
class ConnectionMonitoringDistributorDeliveryStructure(
    AbstractServiceDeliveryStructure
):
    """
    Type for Distributor Delivery for Connection Monitoring Service.

    :ivar wait_prolonged_departure: An action to delay the Distributor
        (fetcher) until a specified time.
    :ivar stopping_position_changed_departure: A Change to a stop
        position.
    :ivar distributor_departure_cancellation: Deletion of previous
        connection.
    :ivar extensions:
    :ivar version: Version number of response. Fixed
    """

    wait_prolonged_departure: list[WaitProlongedDepartureStructure] = field(
        default_factory=list,
        metadata={
            "name": "WaitProlongedDeparture",
            "type": "Element",
            "namespace": "http://www.siri.org.uk/siri",
        },
    )
    stopping_position_changed_departure: list[
        StoppingPositionChangedDepartureStructure
    ] = field(
        default_factory=list,
        metadata={
            "name": "StoppingPositionChangedDeparture",
            "type": "Element",
            "namespace": "http://www.siri.org.uk/siri",
        },
    )
    distributor_departure_cancellation: list[
        DistributorDepartureCancellationStructure
    ] = field(
        default_factory=list,
        metadata={
            "name": "DistributorDepartureCancellation",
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
