from __future__ import annotations

from dataclasses import dataclass

from siri.models.info_message_cancellation_structure import (
    InfoMessageCancellationStructure,
)

__NAMESPACE__ = "http://www.siri.org.uk/siri"


@dataclass(kw_only=True)
class GeneralMessageCancellation(InfoMessageCancellationStructure):
    """
    A revocation of a previous message.
    """

    class Meta:
        namespace = "http://www.siri.org.uk/siri"
