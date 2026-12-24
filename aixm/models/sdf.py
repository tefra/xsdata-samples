from __future__ import annotations

from dataclasses import dataclass

from aixm.models.sdftype import Sdftype

__NAMESPACE__ = "http://www.aixm.aero/schema/5.1.1"


@dataclass(kw_only=True)
class Sdf(Sdftype):
    class Meta:
        name = "SDF"
        namespace = "http://www.aixm.aero/schema/5.1.1"
