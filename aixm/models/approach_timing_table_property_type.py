from __future__ import annotations

from dataclasses import dataclass, field

from aixm.models.abstract_aixmproperty_type import AbstractAixmpropertyType
from aixm.models.approach_timing_table import ApproachTimingTable

__NAMESPACE__ = "http://www.aixm.aero/schema/5.1.1"


@dataclass(kw_only=True)
class ApproachTimingTablePropertyType(AbstractAixmpropertyType):
    approach_timing_table: ApproachTimingTable | None = field(
        metadata={
            "name": "ApproachTimingTable",
            "type": "Element",
            "namespace": "http://www.aixm.aero/schema/5.1.1",
        }
    )
