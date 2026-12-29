from __future__ import annotations

from dataclasses import dataclass, field

from generali.models.com.generali.enterprise_services.core.gbo.common.core_types.v1.date_time_type import (
    DateTimeType,
)
from generali.models.com.generali.enterprise_services.core.gbo.common.core_types.v1.duration_type import (
    DurationType,
)

__NAMESPACE__ = "http://generali.com/enterprise-services/core/gbo/common/v1"


@dataclass(kw_only=True)
class TimePeriodType:
    """
    A component that states the date and time from which this business
    object is effective (or valid) and the date and time to which it is
    effective.

    Again the ISO8601 standard must be used.
    """

    from_date_time: DateTimeType | None = field(
        default=None,
        metadata={
            "name": "FromDateTime",
            "type": "Element",
            "namespace": "http://generali.com/enterprise-services/core/gbo/common/v1",
            "doc": (
                "The timestamp from which the business object or component is "
                "effective."
            ),
        },
    )
    to_date_time: DateTimeType | None = field(
        default=None,
        metadata={
            "name": "ToDateTime",
            "type": "Element",
            "namespace": "http://generali.com/enterprise-services/core/gbo/common/v1",
            "doc": (
                "The timestamp to which the business object or component is "
                "effective."
            ),
        },
    )
    duration: DurationType | None = field(
        default=None,
        metadata={
            "name": "Duration",
            "type": "Element",
            "namespace": "http://generali.com/enterprise-services/core/gbo/common/v1",
            "doc": "The duration from the start date of the time period.",
        },
    )
