from __future__ import annotations

from dataclasses import dataclass

from aixm.models.abstract_dq_logical_consistency_type import (
    AbstractDqLogicalConsistencyType,
)

__NAMESPACE__ = "http://www.isotc211.org/2005/gmd"


@dataclass(kw_only=True)
class AbstractDqLogicalConsistency(AbstractDqLogicalConsistencyType):
    class Meta:
        name = "AbstractDQ_LogicalConsistency"
        namespace = "http://www.isotc211.org/2005/gmd"
