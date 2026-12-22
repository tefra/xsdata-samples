from __future__ import annotations

from dataclasses import dataclass

from siri.models.message_qualifier_structure import MessageQualifierStructure

__NAMESPACE__ = "http://www.siri.org.uk/siri"


@dataclass(kw_only=True)
class MessageRefStructure(MessageQualifierStructure):
    """
    Type for reference to a message.
    """
