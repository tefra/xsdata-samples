from __future__ import annotations

from dataclasses import dataclass, field

from generali.models.com.generali.enterprise_services.core.gbo.common.core_types.v1.date_time_type import (
    DateTimeType,
)
from generali.models.com.generali.enterprise_services.core.gbo.common.v1.header_type_properties import (
    HeaderTypeProperties,
)
from generali.models.com.generali.enterprise_services.core.gbo.common.v1.header_type_target_systems import (
    HeaderTypeTargetSystems,
)

__NAMESPACE__ = "http://generali.com/enterprise-services/core/gbo/common/v1"


@dataclass(kw_only=True)
class HeaderType:
    """
    The header is mandatory for all messages and provides information that
    a service may need in order to communicate or process the message.

    It contains non-business fields which assist in the handling of the
    message, such as a ConversationID, for auditing/tracking.
    """

    source_system: str | None = field(
        default=None,
        metadata={
            "name": "SourceSystem",
            "type": "Element",
            "namespace": "http://generali.com/enterprise-services/core/gbo/common/v1",
            "doc": "The identifier of the system that generated the message.",
        },
    )
    target_systems: HeaderTypeTargetSystems | None = field(
        default=None,
        metadata={
            "name": "TargetSystems",
            "type": "Element",
            "namespace": "http://generali.com/enterprise-services/core/gbo/common/v1",
            "doc": "The identifier of the target system(s).",
        },
    )
    conversation_id: str | None = field(
        default=None,
        metadata={
            "name": "ConversationID",
            "type": "Element",
            "namespace": "http://generali.com/enterprise-services/core/gbo/common/v1",
            "doc": (
                "Identifies a conversation or flow of a message through a "
                "series of services. This allows the life of a request to be "
                "tracked from the point it is received in the integration "
                "layer, through to its eventual destination.\n\nThis is used "
                "to enable visibility of multiple message hops in a single "
                "integration flow. Correlation of individual messages for "
                "interaction purposes (for example Request-Reply), should be "
                "achieved using the wsa:RelatesTo element instead."
            ),
        },
    )
    message_id: str | None = field(
        default=None,
        metadata={
            "name": "MessageID",
            "type": "Element",
            "namespace": "http://generali.com/enterprise-services/core/gbo/common/v1",
            "doc": "The Identifier of the transmission.",
        },
    )
    properties: HeaderTypeProperties | None = field(
        default=None,
        metadata={
            "name": "Properties",
            "type": "Element",
            "namespace": "http://generali.com/enterprise-services/core/gbo/common/v1",
            "doc": "The identifier of the target system(s).",
        },
    )
    creation_date_time: DateTimeType | None = field(
        default=None,
        metadata={
            "name": "CreationDateTime",
            "type": "Element",
            "namespace": "http://generali.com/enterprise-services/core/gbo/common/v1",
            "doc": "The date and time that this message was generated.",
        },
    )
    event: str | None = field(
        default=None,
        metadata={
            "name": "Event",
            "type": "Element",
            "namespace": "http://generali.com/enterprise-services/core/gbo/common/v1",
        },
    )
