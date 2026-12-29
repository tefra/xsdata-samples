from __future__ import annotations

from dataclasses import dataclass, field

from xsdata.models.datatype import XmlDateTime

from generali.models.com.generali.enterprise_services.core.gbo.common.headers.v1.base_system_traceability_type import (
    BaseSystemTraceabilityType,
)

__NAMESPACE__ = (
    "http://generali.com/enterprise-services/core/gbo/common/headers/v1"
)


@dataclass(kw_only=True)
class TargetType(BaseSystemTraceabilityType):
    """
    The specification of the target country, locale, system of the message.
    """

    received_date_time: XmlDateTime | None = field(
        default=None,
        metadata={
            "name": "ReceivedDateTime",
            "type": "Element",
            "namespace": "http://generali.com/enterprise-services/core/gbo/common/headers/v1",
            "doc": (
                "The date and time the message was received at the target "
                "system. Only applicable when the target header is part of a "
                "response message."
            ),
        },
    )
