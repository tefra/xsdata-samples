from __future__ import annotations

from dataclasses import dataclass

from siri.models.timetabled_feeder_arrival_structure import (
    TimetabledFeederArrivalStructure,
)

__NAMESPACE__ = "http://www.siri.org.uk/siri"


@dataclass(kw_only=True)
class TimetabledFeederArrival(TimetabledFeederArrivalStructure):
    """
    A feeder arrival at the arrival SCHEDUELD STOP POINT of the CONNECTION
    link.
    """

    class Meta:
        namespace = "http://www.siri.org.uk/siri"
