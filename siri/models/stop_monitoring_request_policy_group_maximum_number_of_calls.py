from __future__ import annotations

from dataclasses import dataclass, field

__NAMESPACE__ = "http://www.siri.org.uk/siri"


@dataclass(kw_only=True)
class StopMonitoringRequestPolicyGroupMaximumNumberOfCalls:
    """
    :ivar previous: Maximum number of ONWARDS CALLs to include in
        results. Only applies if StopMonitoringDetailLevel of 'calls'
        specified. Zero for none. If StopMonitoringDetailLevel of
        'calls' specified but MaximumNumberOfCalls.Previous absent,
        include all ONWARDS CALLs.
    :ivar onwards: Maximum number of ONWARDS CALLs to include in
        results. Zero for none. Only applies if
        StopMonitoringDetailLevel of 'calls'specified. Zero for none. If
        StopMonitoringDetailLevel of 'calls' specified but
        MaximumNumberOfCalls.Onwards absent, include all ONWARDS CALLs.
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
