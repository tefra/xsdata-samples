from __future__ import annotations

from dataclasses import dataclass

from siri.models.dated_timetable_version_frame_structure import (
    DatedTimetableVersionFrameStructure,
)

__NAMESPACE__ = "http://www.siri.org.uk/siri"


@dataclass(kw_only=True)
class DatedTimetableVersionFrame(DatedTimetableVersionFrameStructure):
    """
    A TIMETABLE FRAME to run on a specified date.
    """

    class Meta:
        namespace = "http://www.siri.org.uk/siri"
