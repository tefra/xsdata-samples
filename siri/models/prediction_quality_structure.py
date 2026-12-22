from __future__ import annotations

from dataclasses import dataclass, field
from decimal import Decimal

from xsdata.models.datatype import XmlDateTime

from siri.models.quality_index_enumeration import QualityIndexEnumeration

__NAMESPACE__ = "http://www.siri.org.uk/siri"


@dataclass(kw_only=True)
class PredictionQualityStructure:
    """
    Type for Prediction Quality quantifcation.

    :ivar prediction_level: An approxiimate characterisation of
        prediction quality as one of five values. (since SIRI 2.0)
    :ivar percentile: Percentile associated with range as specified by
        lower and upper bound. (since SIRI 2.0)
    :ivar lower_time_limit: Lower bound on time of prediction for
        confidence level if different from defaults. (since SIRI 2.0)
    :ivar higher_time_limit: Upper bound on time of prediction for
        confidence level if different from defaults. (since SIRI 2.0)
    """

    prediction_level: QualityIndexEnumeration = field(
        metadata={
            "name": "PredictionLevel",
            "type": "Element",
            "namespace": "http://www.siri.org.uk/siri",
        }
    )
    percentile: Decimal | None = field(
        default=None,
        metadata={
            "name": "Percentile",
            "type": "Element",
            "namespace": "http://www.siri.org.uk/siri",
            "empty_value": "0.9",
        },
    )
    lower_time_limit: XmlDateTime | None = field(
        default=None,
        metadata={
            "name": "LowerTimeLimit",
            "type": "Element",
            "namespace": "http://www.siri.org.uk/siri",
        },
    )
    higher_time_limit: XmlDateTime | None = field(
        default=None,
        metadata={
            "name": "HigherTimeLimit",
            "type": "Element",
            "namespace": "http://www.siri.org.uk/siri",
        },
    )
