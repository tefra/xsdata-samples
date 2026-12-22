from __future__ import annotations

from dataclasses import dataclass, field

from siri.models.abstract_referencing_item_structure import (
    AbstractReferencingItemStructure,
)
from siri.models.extensions_1 import Extensions1
from siri.models.info_channel_ref_structure import InfoChannelRefStructure
from siri.models.info_message_ref_structure import InfoMessageRefStructure

__NAMESPACE__ = "http://www.siri.org.uk/siri"


@dataclass(kw_only=True)
class InfoMessageCancellationStructure(AbstractReferencingItemStructure):
    """
    Type for Revocation of a previous message.

    :ivar info_message_identifier: Identifier of message. Unique within
        service and Producer participant.
    :ivar info_channel_ref: Info Channel to which message belongs.
    :ivar extensions:
    """

    info_message_identifier: InfoMessageRefStructure = field(
        metadata={
            "name": "InfoMessageIdentifier",
            "type": "Element",
            "namespace": "http://www.siri.org.uk/siri",
        }
    )
    info_channel_ref: InfoChannelRefStructure | None = field(
        default=None,
        metadata={
            "name": "InfoChannelRef",
            "type": "Element",
            "namespace": "http://www.siri.org.uk/siri",
        },
    )
    extensions: Extensions1 | None = field(
        default=None,
        metadata={
            "name": "Extensions",
            "type": "Element",
            "namespace": "http://www.siri.org.uk/siri",
        },
    )
