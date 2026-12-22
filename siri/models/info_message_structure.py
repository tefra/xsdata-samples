from __future__ import annotations

from dataclasses import dataclass, field

from xsdata.models.datatype import XmlDateTime

from siri.models.abstract_identified_item_structure import (
    AbstractIdentifiedItemStructure,
)
from siri.models.extensions_1 import Extensions1
from siri.models.info_channel_ref_structure import InfoChannelRefStructure
from siri.models.info_message_ref_structure import InfoMessageRefStructure
from siri.models.situation_ref import SituationRef

__NAMESPACE__ = "http://www.siri.org.uk/siri"


@dataclass(kw_only=True)
class InfoMessageStructure(AbstractIdentifiedItemStructure):
    """
    Type for an Info Message. @formatRef.

    :ivar info_message_identifier: Unique identifier of message.
    :ivar info_message_version: Optional version number of update to
        previous message.
    :ivar info_channel_ref: Info Channel to which message belongs.
    :ivar valid_until_time: Time until when message is valid. If absent
        unopen ended.
    :ivar situation_ref:
    :ivar content: Message Content. Format is specified by Format Ref.
    :ivar extensions:
    :ivar format_ref: Reference to a format of the Content. If absent,
        free text.
    """

    info_message_identifier: InfoMessageRefStructure = field(
        metadata={
            "name": "InfoMessageIdentifier",
            "type": "Element",
            "namespace": "http://www.siri.org.uk/siri",
        }
    )
    info_message_version: int | None = field(
        default=None,
        metadata={
            "name": "InfoMessageVersion",
            "type": "Element",
            "namespace": "http://www.siri.org.uk/siri",
        },
    )
    info_channel_ref: InfoChannelRefStructure | None = field(
        default=None,
        metadata={
            "name": "InfoChannelRef",
            "type": "Element",
            "namespace": "http://www.siri.org.uk/siri",
        },
    )
    valid_until_time: XmlDateTime | None = field(
        default=None,
        metadata={
            "name": "ValidUntilTime",
            "type": "Element",
            "namespace": "http://www.siri.org.uk/siri",
        },
    )
    situation_ref: SituationRef | None = field(
        default=None,
        metadata={
            "name": "SituationRef",
            "type": "Element",
            "namespace": "http://www.siri.org.uk/siri",
        },
    )
    content: object | None = field(
        default=None,
        metadata={
            "name": "Content",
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
    format_ref: str | None = field(
        default=None,
        metadata={
            "name": "formatRef",
            "type": "Attribute",
        },
    )
