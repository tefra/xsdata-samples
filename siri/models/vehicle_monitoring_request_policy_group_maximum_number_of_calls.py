from __future__ import annotations

from dataclasses import dataclass, field

__NAMESPACE__ = "http://www.siri.org.uk/siri"


@dataclass(kw_only=True)
class VehicleMonitoringRequestPolicyGroupMaximumNumberOfCalls:
    """
    :ivar previous: Maximum number of previous calls to include. Only
        applies if VehicleMonitoringDetailLevel of Calls specified. Zero
        for none. If VehicleMonitoringDetailLevel of Calls specified but
        MaximumNumberOfCalls.Previous absent, include all previous
        calls. (since SIRI 2.0).
    :ivar onwards: Maximum number of onwards calls to include. Zero for
        none. Only applies if VehicleMonitoringDetailLevel of 'calls'
        specified. Zero for none. If VehicleMonitoringDetailLevel calls
        specified but MaximumNumberOfCalls.Onwards absent, include all
        onwards calls. (since SIRI 2.0).
    """

    class Meta:
        global_type = False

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
