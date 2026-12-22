from __future__ import annotations

from dataclasses import dataclass, field

from siri.models.abstract_topic_permission_structure import (
    AbstractTopicPermissionStructure,
)
from siri.models.monitoring_ref_structure import MonitoringRefStructure

__NAMESPACE__ = "http://www.siri.org.uk/siri"


@dataclass(kw_only=True)
class StopMonitorPermissionStructure(AbstractTopicPermissionStructure):
    """
    Type for Monitoring Point (LOGICAL DISPLAY) Permission.

    :ivar monitoring_ref: Reference to a Stop Monitoring point (LOGICAL
        DISPLAY) to which permission applies.
    """

    monitoring_ref: MonitoringRefStructure = field(
        metadata={
            "name": "MonitoringRef",
            "type": "Element",
            "namespace": "http://www.siri.org.uk/siri",
        }
    )
