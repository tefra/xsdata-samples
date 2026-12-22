from __future__ import annotations

from dataclasses import dataclass

from siri.models.info_message_structure import InfoMessageStructure

__NAMESPACE__ = "http://www.siri.org.uk/siri"


@dataclass(kw_only=True)
class GeneralMessage(InfoMessageStructure):
    """
    An informative message.
    """

    class Meta:
        namespace = "http://www.siri.org.uk/siri"
