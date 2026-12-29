from __future__ import annotations

from dataclasses import dataclass, field

from generali.models.com.generali.enterprise_services.core.gbo.common.headers.v1.base_header_type import (
    BaseHeaderType,
)

__NAMESPACE__ = (
    "http://generali.com/enterprise-services/core/gbo/common/headers/v1"
)


@dataclass(kw_only=True)
class TrackingType(BaseHeaderType):
    """
    Holds in-flight tracking information.
    """

    tracking_id: str = field(
        metadata={
            "name": "TrackingID",
            "type": "Element",
            "namespace": "http://generali.com/enterprise-services/core/gbo/common/headers/v1",
            "doc": (
                "A identifier used to track a set of messages across a number "
                "of individual request/response interactions. This ID may "
                "exceed a process boundary."
            ),
        }
    )
    conversation_id: str = field(
        metadata={
            "name": "ConversationID",
            "type": "Element",
            "namespace": "http://generali.com/enterprise-services/core/gbo/common/headers/v1",
            "doc": (
                "A identifier used to track a set of messages across a number "
                "of individual request/response interactions within a process,"
                " identifies the process instance. This ID may not exceed a "
                "process boundary."
            ),
        }
    )
