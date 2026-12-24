from __future__ import annotations

from dataclasses import dataclass

from aixm.models.route_dmetype import RouteDmetype

__NAMESPACE__ = "http://www.aixm.aero/schema/5.1.1"


@dataclass(kw_only=True)
class RouteDme(RouteDmetype):
    class Meta:
        name = "RouteDME"
        namespace = "http://www.aixm.aero/schema/5.1.1"
