from __future__ import annotations

from dataclasses import dataclass

from aixm.models.point_reference_type import PointReferenceType

__NAMESPACE__ = "http://www.aixm.aero/schema/5.1.1"


@dataclass(kw_only=True)
class PointReference(PointReferenceType):
    class Meta:
        namespace = "http://www.aixm.aero/schema/5.1.1"
