from __future__ import annotations

from enum import StrEnum

__NAMESPACE__ = "http://datex2.eu/schema/3/vms"


class WorkingStatusEnum1(StrEnum):
    BLANK = "blank"
    COVERED = "covered"
    NOT_WORKING = "notWorking"
    WORKING = "working"
    EXTENDED = "_extended"
