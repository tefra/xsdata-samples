from __future__ import annotations

from dataclasses import dataclass, field

from generali.models.com.generali.enterprise_services.core.gbo.common.faults.v1.failure_type import (
    FailureType,
)

__NAMESPACE__ = (
    "http://generali.com/enterprise-services/core/gbo/common/faults/v1"
)


@dataclass(kw_only=True)
class FaultTypeFailures:
    class Meta:
        global_type = False

    failure: list[FailureType] = field(
        default_factory=list,
        metadata={
            "name": "Failure",
            "type": "Element",
            "namespace": "http://generali.com/enterprise-services/core/gbo/common/faults/v1",
            "min_occurs": 1,
            "doc": (
                "A component that describes individual failures within the "
                "fault. This component is used to support multiple causes to "
                "the fault, i.e. where the fault is generated from one or more"
                " API calls or one or more validation failures."
            ),
        },
    )
