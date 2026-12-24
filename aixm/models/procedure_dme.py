from __future__ import annotations

from dataclasses import dataclass

from aixm.models.procedure_dmetype import ProcedureDmetype

__NAMESPACE__ = "http://www.aixm.aero/schema/5.1.1"


@dataclass(kw_only=True)
class ProcedureDme(ProcedureDmetype):
    class Meta:
        name = "ProcedureDME"
        namespace = "http://www.aixm.aero/schema/5.1.1"
