from __future__ import annotations

from dataclasses import dataclass, field

from aixm.models.actuate_type import ActuateType
from aixm.models.dq_accuracy_of_atime_measurement import (
    DqAccuracyOfAtimeMeasurement,
)
from aixm.models.dq_temporal_consistency import DqTemporalConsistency
from aixm.models.dq_temporal_validity import DqTemporalValidity
from aixm.models.nil_reason_enumeration_value import NilReasonEnumerationValue
from aixm.models.show_type import ShowType
from aixm.models.type_type import TypeType

__NAMESPACE__ = "http://www.isotc211.org/2005/gmd"


@dataclass(kw_only=True)
class DqTemporalAccuracyPropertyType:
    class Meta:
        name = "DQ_TemporalAccuracy_PropertyType"

    dq_accuracy_of_atime_measurement_or_dq_temporal_consistency_or_dq_temporal_validity: (
        DqAccuracyOfAtimeMeasurement
        | DqTemporalConsistency
        | DqTemporalValidity
        | None
    ) = field(
        default=None,
        metadata={
            "type": "Elements",
            "choices": (
                {
                    "name": "DQ_AccuracyOfATimeMeasurement",
                    "type": DqAccuracyOfAtimeMeasurement,
                    "namespace": "http://www.isotc211.org/2005/gmd",
                },
                {
                    "name": "DQ_TemporalConsistency",
                    "type": DqTemporalConsistency,
                    "namespace": "http://www.isotc211.org/2005/gmd",
                },
                {
                    "name": "DQ_TemporalValidity",
                    "type": DqTemporalValidity,
                    "namespace": "http://www.isotc211.org/2005/gmd",
                },
            ),
        },
    )
    type_value: TypeType = field(
        init=False,
        default=TypeType.SIMPLE,
        metadata={
            "name": "type",
            "type": "Attribute",
            "namespace": "http://www.w3.org/1999/xlink",
        },
    )
    href: str | None = field(
        default=None,
        metadata={
            "type": "Attribute",
            "namespace": "http://www.w3.org/1999/xlink",
        },
    )
    role: str | None = field(
        default=None,
        metadata={
            "type": "Attribute",
            "namespace": "http://www.w3.org/1999/xlink",
            "min_length": 1,
        },
    )
    arcrole: str | None = field(
        default=None,
        metadata={
            "type": "Attribute",
            "namespace": "http://www.w3.org/1999/xlink",
            "min_length": 1,
        },
    )
    title: str | None = field(
        default=None,
        metadata={
            "type": "Attribute",
            "namespace": "http://www.w3.org/1999/xlink",
        },
    )
    show: ShowType | None = field(
        default=None,
        metadata={
            "type": "Attribute",
            "namespace": "http://www.w3.org/1999/xlink",
        },
    )
    actuate: ActuateType | None = field(
        default=None,
        metadata={
            "type": "Attribute",
            "namespace": "http://www.w3.org/1999/xlink",
        },
    )
    uuidref: str | None = field(
        default=None,
        metadata={
            "type": "Attribute",
        },
    )
    nil_reason: str | NilReasonEnumerationValue | None = field(
        default=None,
        metadata={
            "name": "nilReason",
            "type": "Attribute",
            "namespace": "http://www.isotc211.org/2005/gco",
            "pattern": r"other:\w{2,}",
        },
    )
