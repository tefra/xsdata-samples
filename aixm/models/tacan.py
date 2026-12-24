from __future__ import annotations

from dataclasses import dataclass

from aixm.models.tacantype import Tacantype

__NAMESPACE__ = "http://www.aixm.aero/schema/5.1.1"


@dataclass(kw_only=True)
class Tacan(Tacantype):
    class Meta:
        name = "TACAN"
        namespace = "http://www.aixm.aero/schema/5.1.1"
