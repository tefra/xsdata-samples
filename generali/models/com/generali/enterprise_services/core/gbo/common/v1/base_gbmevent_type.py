from __future__ import annotations

from dataclasses import dataclass, field

from generali.models.com.generali.enterprise_services.core.gbo.common.v1.base_gbmtype import (
    BaseGbmtype,
)
from generali.models.com.generali.enterprise_services.core.gbo.common.v1.event_code_type import (
    EventCodeType,
)

__NAMESPACE__ = "http://generali.com/enterprise-services/core/gbo/common/v1"


@dataclass(kw_only=True)
class BaseGbmeventType(BaseGbmtype):
    """
    The base definition of all business events and notifications.
    """

    class Meta:
        name = "BaseGBMEventType"

    event_code: EventCodeType = field(
        metadata={
            "name": "eventCode",
            "type": "Attribute",
            "doc": (
                "A value representing the event that occurred on the "
                "publishing system to generate this notify event."
            ),
        }
    )
    business_event_code: str | None = field(
        default=None,
        metadata={
            "name": "businessEventCode",
            "type": "Attribute",
            "doc": (
                "A value representing the business event that occurred on the "
                "publishing system to generate this notify event."
            ),
        },
    )
