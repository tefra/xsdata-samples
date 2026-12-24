from __future__ import annotations

from dataclasses import dataclass

from aixm.models.dq_accuracy_of_atime_measurement_type import (
    DqAccuracyOfAtimeMeasurementType,
)

__NAMESPACE__ = "http://www.isotc211.org/2005/gmd"


@dataclass(kw_only=True)
class DqAccuracyOfAtimeMeasurement(DqAccuracyOfAtimeMeasurementType):
    class Meta:
        name = "DQ_AccuracyOfATimeMeasurement"
        namespace = "http://www.isotc211.org/2005/gmd"
