from __future__ import annotations

from dataclasses import dataclass, field

from xsdata.models.datatype import XmlDuration

from siri.models.abstract_subscription_structure import (
    AbstractSubscriptionStructure,
)
from siri.models.extensions_1 import Extensions1
from siri.models.vehicle_monitoring_request_1 import VehicleMonitoringRequest1

__NAMESPACE__ = "http://www.siri.org.uk/siri"


@dataclass(kw_only=True)
class VehicleMonitoringSubscriptionStructure(AbstractSubscriptionStructure):
    """
    Type for Subscription Request for Vehicle Monitoring Service.

    :ivar vehicle_monitoring_request:
    :ivar incremental_updates: Whether the producer will return the
        complete set of current data, or only provide updates to this
        data, i.e. additions, modifications and deletions. If false or
        omitted, each subscription response will contain the full
        information as specified in this request.
    :ivar change_before_updates: The amount of change to the VEHICLE
        expected arrival time at next stop that can happen before an
        update is sent (i.e. if ChangeBeforeUpdate is set to 2 minutes,
        the subscriber will not be told that a bus is 30 seconds delayed
        - an update will only be sent when the bus is at least 2 minutes
        delayed).
    :ivar update_interval: Time interval in seconds in which new data is
        to be transmitted. If unspecified, default to system
        configuration.
    :ivar extensions:
    """

    vehicle_monitoring_request: VehicleMonitoringRequest1 = field(
        metadata={
            "name": "VehicleMonitoringRequest",
            "type": "Element",
            "namespace": "http://www.siri.org.uk/siri",
        }
    )
    incremental_updates: bool | None = field(
        default=None,
        metadata={
            "name": "IncrementalUpdates",
            "type": "Element",
            "namespace": "http://www.siri.org.uk/siri",
            "empty_value": "false",
        },
    )
    change_before_updates: XmlDuration | None = field(
        default=None,
        metadata={
            "name": "ChangeBeforeUpdates",
            "type": "Element",
            "namespace": "http://www.siri.org.uk/siri",
        },
    )
    update_interval: XmlDuration | None = field(
        default=None,
        metadata={
            "name": "UpdateInterval",
            "type": "Element",
            "namespace": "http://www.siri.org.uk/siri",
            "min_inclusive": XmlDuration("PT0S"),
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
