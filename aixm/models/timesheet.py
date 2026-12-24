from __future__ import annotations

from dataclasses import dataclass

from aixm.models.timesheet_type import TimesheetType

__NAMESPACE__ = "http://www.aixm.aero/schema/5.1.1"


@dataclass(kw_only=True)
class Timesheet(TimesheetType):
    class Meta:
        namespace = "http://www.aixm.aero/schema/5.1.1"
