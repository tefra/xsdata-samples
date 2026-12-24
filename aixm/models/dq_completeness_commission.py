from __future__ import annotations

from dataclasses import dataclass

from aixm.models.dq_completeness_commission_type import (
    DqCompletenessCommissionType,
)

__NAMESPACE__ = "http://www.isotc211.org/2005/gmd"


@dataclass(kw_only=True)
class DqCompletenessCommission(DqCompletenessCommissionType):
    class Meta:
        name = "DQ_CompletenessCommission"
        namespace = "http://www.isotc211.org/2005/gmd"
