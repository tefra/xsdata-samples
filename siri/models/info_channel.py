from __future__ import annotations

from dataclasses import dataclass

from siri.models.info_channel_structure import InfoChannelStructure

__NAMESPACE__ = "http://www.siri.org.uk/siri"


@dataclass(kw_only=True)
class InfoChannel(InfoChannelStructure):
    """
    Info Channel supported by Producer service.
    """

    class Meta:
        namespace = "http://www.siri.org.uk/siri"
