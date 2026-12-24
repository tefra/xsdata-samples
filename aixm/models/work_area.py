from __future__ import annotations

from dataclasses import dataclass

from aixm.models.work_area_type import WorkAreaType

__NAMESPACE__ = "http://www.aixm.aero/schema/5.1.1"


@dataclass(kw_only=True)
class WorkArea(WorkAreaType):
    class Meta:
        namespace = "http://www.aixm.aero/schema/5.1.1"
