from __future__ import annotations

from dataclasses import dataclass

from aixm.models.dq_non_quantitative_attribute_accuracy_type import (
    DqNonQuantitativeAttributeAccuracyType,
)

__NAMESPACE__ = "http://www.isotc211.org/2005/gmd"


@dataclass(kw_only=True)
class DqNonQuantitativeAttributeAccuracy(
    DqNonQuantitativeAttributeAccuracyType
):
    class Meta:
        name = "DQ_NonQuantitativeAttributeAccuracy"
        namespace = "http://www.isotc211.org/2005/gmd"
