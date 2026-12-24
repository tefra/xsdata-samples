from __future__ import annotations

from dataclasses import dataclass, field

from aixm.models.abstract_aixmfeature_base_type import (
    AbstractAixmfeatureBaseType,
)
from aixm.models.message_metadata_property_type import (
    MessageMetadataPropertyType,
)
from aixm.models.sequence_number import SequenceNumber

__NAMESPACE__ = "http://www.aixm.aero/schema/5.1.1"


@dataclass(kw_only=True)
class AbstractAixmmessageBaseType(AbstractAixmfeatureBaseType):
    class Meta:
        name = "AbstractAIXMMessageBaseType"

    sequence_number: SequenceNumber | None = field(
        default=None,
        metadata={
            "name": "sequenceNumber",
            "type": "Element",
            "namespace": "http://www.aixm.aero/schema/5.1.1",
        },
    )
    message_metadata: MessageMetadataPropertyType | None = field(
        default=None,
        metadata={
            "name": "messageMetadata",
            "type": "Element",
            "namespace": "http://www.aixm.aero/schema/5.1.1",
        },
    )
