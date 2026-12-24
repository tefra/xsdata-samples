from __future__ import annotations

from dataclasses import dataclass

from aixm.models.approach_timing_table_type import ApproachTimingTableType

__NAMESPACE__ = "http://www.aixm.aero/schema/5.1.1"


@dataclass(kw_only=True)
class ApproachTimingTable(ApproachTimingTableType):
    class Meta:
        namespace = "http://www.aixm.aero/schema/5.1.1"
