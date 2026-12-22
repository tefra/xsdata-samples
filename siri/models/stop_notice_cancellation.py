from __future__ import annotations

from dataclasses import dataclass

from siri.models.stop_notice_cancellation_structure import (
    StopNoticeCancellationStructure,
)

__NAMESPACE__ = "http://www.siri.org.uk/siri"


@dataclass(kw_only=True)
class StopNoticeCancellation(StopNoticeCancellationStructure):
    """
    Reference to an previously communicated Notice which should now be
    removed from the arrival/departure board for the stop.
    """

    class Meta:
        namespace = "http://www.siri.org.uk/siri"
