from __future__ import annotations

from dataclasses import dataclass, field

from siri.models.capability_access_control_structure import (
    CapabilityAccessControlStructure,
)
from siri.models.check_line_ref import CheckLineRef
from siri.models.check_monitoring_ref import CheckMonitoringRef
from siri.models.check_operator_ref import CheckOperatorRef

__NAMESPACE__ = "http://www.siri.org.uk/siri"


@dataclass(kw_only=True)
class MonitoringCapabilityAccessControlStructure(
    CapabilityAccessControlStructure
):
    """
    Type for Monitoring Service Capability access control.
    """

    check_operator_ref: CheckOperatorRef | None = field(
        default=None,
        metadata={
            "name": "CheckOperatorRef",
            "type": "Element",
            "namespace": "http://www.siri.org.uk/siri",
        },
    )
    check_line_ref: CheckLineRef | None = field(
        default=None,
        metadata={
            "name": "CheckLineRef",
            "type": "Element",
            "namespace": "http://www.siri.org.uk/siri",
        },
    )
    check_monitoring_ref: CheckMonitoringRef | None = field(
        default=None,
        metadata={
            "name": "CheckMonitoringRef",
            "type": "Element",
            "namespace": "http://www.siri.org.uk/siri",
        },
    )
