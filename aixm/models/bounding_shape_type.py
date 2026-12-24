from __future__ import annotations

from dataclasses import dataclass, field

from aixm.models.envelope import Envelope
from aixm.models.envelope_with_time_period import EnvelopeWithTimePeriod
from aixm.models.nil_reason_enumeration_value import NilReasonEnumerationValue
from aixm.models.null import Null

__NAMESPACE__ = "http://www.opengis.net/gml/3.2"


@dataclass(kw_only=True)
class BoundingShapeType:
    envelope_with_time_period_or_envelope_or_null: (
        EnvelopeWithTimePeriod | Envelope | Null | None
    ) = field(
        default=None,
        metadata={
            "type": "Elements",
            "choices": (
                {
                    "name": "EnvelopeWithTimePeriod",
                    "type": EnvelopeWithTimePeriod,
                    "namespace": "http://www.opengis.net/gml/3.2",
                },
                {
                    "name": "Envelope",
                    "type": Envelope,
                    "namespace": "http://www.opengis.net/gml/3.2",
                },
                {
                    "name": "Null",
                    "type": Null,
                    "namespace": "http://www.opengis.net/gml/3.2",
                },
            ),
        },
    )
    nil_reason: str | NilReasonEnumerationValue | None = field(
        default=None,
        metadata={
            "name": "nilReason",
            "type": "Attribute",
            "pattern": r"other:\w{2,}",
        },
    )
