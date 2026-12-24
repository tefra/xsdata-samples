from __future__ import annotations

from dataclasses import dataclass

from aixm.models.dq_domain_consistency_type import DqDomainConsistencyType

__NAMESPACE__ = "http://www.isotc211.org/2005/gmd"


@dataclass(kw_only=True)
class DqDomainConsistency(DqDomainConsistencyType):
    class Meta:
        name = "DQ_DomainConsistency"
        namespace = "http://www.isotc211.org/2005/gmd"
