from __future__ import annotations

from dataclasses import dataclass

from siri.models.stop_notice_structure import StopNoticeStructure

__NAMESPACE__ = "http://www.siri.org.uk/siri"


@dataclass(kw_only=True)
class StopNotice(StopNoticeStructure):
    """
    Notice for stop.
    """

    class Meta:
        namespace = "http://www.siri.org.uk/siri"
