from __future__ import annotations

from dataclasses import dataclass

from aixm.models.dmetype import Dmetype

__NAMESPACE__ = "http://www.aixm.aero/schema/5.1.1"


@dataclass(kw_only=True)
class Dme(Dmetype):
    class Meta:
        name = "DME"
        namespace = "http://www.aixm.aero/schema/5.1.1"
