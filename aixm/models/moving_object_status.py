from __future__ import annotations

from dataclasses import dataclass

from aixm.models.moving_object_status_type import MovingObjectStatusType

__NAMESPACE__ = "http://www.opengis.net/gml/3.2"


@dataclass(kw_only=True)
class MovingObjectStatus(MovingObjectStatusType):
    class Meta:
        namespace = "http://www.opengis.net/gml/3.2"
