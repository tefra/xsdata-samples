from __future__ import annotations

from dataclasses import dataclass

from aixm.models.standard_level_table_type import StandardLevelTableType

__NAMESPACE__ = "http://www.aixm.aero/schema/5.1.1"


@dataclass(kw_only=True)
class StandardLevelTable(StandardLevelTableType):
    class Meta:
        namespace = "http://www.aixm.aero/schema/5.1.1"
