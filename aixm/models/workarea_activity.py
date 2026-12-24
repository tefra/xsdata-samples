from __future__ import annotations

from dataclasses import dataclass

from aixm.models.workarea_activity_type import WorkareaActivityType

__NAMESPACE__ = "http://www.aixm.aero/schema/5.1.1"


@dataclass(kw_only=True)
class WorkareaActivity(WorkareaActivityType):
    class Meta:
        namespace = "http://www.aixm.aero/schema/5.1.1"
