from __future__ import annotations

from dataclasses import dataclass

from aixm.models.rules_procedures_type import RulesProceduresType

__NAMESPACE__ = "http://www.aixm.aero/schema/5.1.1"


@dataclass(kw_only=True)
class RulesProcedures(RulesProceduresType):
    class Meta:
        namespace = "http://www.aixm.aero/schema/5.1.1"
