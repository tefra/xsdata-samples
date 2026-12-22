from __future__ import annotations

from dataclasses import dataclass

from siri.models.stop_line_notice_structure import StopLineNoticeStructure

__NAMESPACE__ = "http://www.siri.org.uk/siri"


@dataclass(kw_only=True)
class StopLineNotice(StopLineNoticeStructure):
    """
    LINE notice for stop.
    """

    class Meta:
        namespace = "http://www.siri.org.uk/siri"
