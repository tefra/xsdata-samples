from __future__ import annotations

from dataclasses import dataclass

from aixm.models.vortype import Vortype

__NAMESPACE__ = "http://www.aixm.aero/schema/5.1.1"


@dataclass(kw_only=True)
class Vor(Vortype):
    class Meta:
        name = "VOR"
        namespace = "http://www.aixm.aero/schema/5.1.1"
