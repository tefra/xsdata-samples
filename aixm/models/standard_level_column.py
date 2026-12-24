from __future__ import annotations

from dataclasses import dataclass

from aixm.models.standard_level_column_type import StandardLevelColumnType

__NAMESPACE__ = "http://www.aixm.aero/schema/5.1.1"


@dataclass(kw_only=True)
class StandardLevelColumn(StandardLevelColumnType):
    class Meta:
        namespace = "http://www.aixm.aero/schema/5.1.1"
