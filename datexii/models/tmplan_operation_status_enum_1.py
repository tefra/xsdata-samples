from __future__ import annotations

from enum import StrEnum

__NAMESPACE__ = "http://datex2.eu/schema/3/trafficManagementPlan"


class TmplanOperationStatusEnum1(StrEnum):
    SCHEDULED = "scheduled"
    SCHEDULING_ABORTED = "schedulingAborted"
    SCHEDULING_REJECTED = "schedulingRejected"
    SCHEDULING_REQUESTED = "schedulingRequested"
    EXTENDED = "_extended"
