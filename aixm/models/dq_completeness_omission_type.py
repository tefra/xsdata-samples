from __future__ import annotations

from dataclasses import dataclass

from aixm.models.abstract_dq_completeness_type import (
    AbstractDqCompletenessType,
)

__NAMESPACE__ = "http://www.isotc211.org/2005/gmd"


@dataclass(kw_only=True)
class DqCompletenessOmissionType(AbstractDqCompletenessType):
    class Meta:
        name = "DQ_CompletenessOmission_Type"
