from __future__ import annotations

from dataclasses import dataclass

from aixm.models.dq_topological_consistency_type import (
    DqTopologicalConsistencyType,
)

__NAMESPACE__ = "http://www.isotc211.org/2005/gmd"


@dataclass(kw_only=True)
class DqTopologicalConsistency(DqTopologicalConsistencyType):
    class Meta:
        name = "DQ_TopologicalConsistency"
        namespace = "http://www.isotc211.org/2005/gmd"
