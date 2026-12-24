from __future__ import annotations

from dataclasses import dataclass, field

from aixm.models.abstract_aixmtime_slice_base_type import (
    AbstractAixmtimeSliceBaseType,
)
from aixm.models.correction_number import CorrectionNumber
from aixm.models.feature_lifetime import FeatureLifetime
from aixm.models.feature_time_slice_metadata_property_type import (
    FeatureTimeSliceMetadataPropertyType,
)
from aixm.models.interpretation import Interpretation
from aixm.models.sequence_number import SequenceNumber

__NAMESPACE__ = "http://www.aixm.aero/schema/5.1.1"


@dataclass(kw_only=True)
class AbstractAixmtimeSliceType(AbstractAixmtimeSliceBaseType):
    """
    Adds in the AIXM specific properties, such as 'interpretation'.
    """

    class Meta:
        name = "AbstractAIXMTimeSliceType"

    interpretation: Interpretation = field(
        metadata={
            "type": "Element",
            "namespace": "http://www.aixm.aero/schema/5.1.1",
        }
    )
    sequence_number: SequenceNumber | None = field(
        default=None,
        metadata={
            "name": "sequenceNumber",
            "type": "Element",
            "namespace": "http://www.aixm.aero/schema/5.1.1",
        },
    )
    correction_number: CorrectionNumber | None = field(
        default=None,
        metadata={
            "name": "correctionNumber",
            "type": "Element",
            "namespace": "http://www.aixm.aero/schema/5.1.1",
        },
    )
    time_slice_metadata: FeatureTimeSliceMetadataPropertyType | None = field(
        default=None,
        metadata={
            "name": "timeSliceMetadata",
            "type": "Element",
            "namespace": "http://www.aixm.aero/schema/5.1.1",
        },
    )
    feature_lifetime: FeatureLifetime | None = field(
        default=None,
        metadata={
            "name": "featureLifetime",
            "type": "Element",
            "namespace": "http://www.aixm.aero/schema/5.1.1",
        },
    )
