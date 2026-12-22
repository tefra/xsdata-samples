from __future__ import annotations

from dataclasses import dataclass, field

from siri.models.abstract_topic_permission_structure import (
    AbstractTopicPermissionStructure,
)
from siri.models.vehicle_monitoring_ref_structure import (
    VehicleMonitoringRefStructure,
)

__NAMESPACE__ = "http://www.siri.org.uk/siri"


@dataclass(kw_only=True)
class VehicleMonitorPermissionStructure(AbstractTopicPermissionStructure):
    """
    Type for MonitoringPoint Permission.

    :ivar vehicle_monitoring_ref: Vehicle Monitoring reference for which
        permission is made.
    """

    vehicle_monitoring_ref: VehicleMonitoringRefStructure = field(
        metadata={
            "name": "VehicleMonitoringRef",
            "type": "Element",
            "namespace": "http://www.siri.org.uk/siri",
        }
    )
