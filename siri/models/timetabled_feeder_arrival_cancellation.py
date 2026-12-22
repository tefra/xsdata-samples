from __future__ import annotations

from dataclasses import dataclass

from siri.models.timetabled_feeder_arrival_cancellation_structure import (
    TimetabledFeederArrivalCancellationStructure,
)

__NAMESPACE__ = "http://www.siri.org.uk/siri"


@dataclass(kw_only=True)
class TimetabledFeederArrivalCancellation(
    TimetabledFeederArrivalCancellationStructure
):
    """
    Cancellation of a previously issued Feeder Arrival.
    """

    class Meta:
        namespace = "http://www.siri.org.uk/siri"
