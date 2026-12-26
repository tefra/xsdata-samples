from __future__ import annotations

from dataclasses import dataclass, field
from typing import ForwardRef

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
    :ivar change_before_updates_or_update_interval:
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
    change_before_updates_or_update_interval: (
        VehicleMonitoringSubscriptionStructure.ChangeBeforeUpdates
        | VehicleMonitoringSubscriptionStructure.UpdateInterval
        | None
    ) = field(
        default=None,
        metadata={
            "type": "Elements",
            "choices": (
                {
                    "name": "ChangeBeforeUpdates",
                    "type": ForwardRef(
                        "VehicleMonitoringSubscriptionStructure.ChangeBeforeUpdates"
                    ),
                    "namespace": "http://www.siri.org.uk/siri",
                },
                {
                    "name": "UpdateInterval",
                    "type": ForwardRef(
                        "VehicleMonitoringSubscriptionStructure.UpdateInterval"
                    ),
                    "namespace": "http://www.siri.org.uk/siri",
                },
            ),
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

    @dataclass(kw_only=True)
    class ChangeBeforeUpdates:
        value: XmlDuration = field()

    @dataclass(kw_only=True)
    class UpdateInterval:
        value: XmlDuration = field(
            metadata={
                "min_inclusive": XmlDuration("PT0S"),
            }
        )
