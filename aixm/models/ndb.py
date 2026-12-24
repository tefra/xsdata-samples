from __future__ import annotations

from dataclasses import dataclass

from aixm.models.ndbtype import Ndbtype

__NAMESPACE__ = "http://www.aixm.aero/schema/5.1.1"


@dataclass(kw_only=True)
class Ndb(Ndbtype):
    class Meta:
        name = "NDB"
        namespace = "http://www.aixm.aero/schema/5.1.1"
