from __future__ import annotations

from dataclasses import dataclass, field

from xsdata.models.datatype import XmlDateTime

from npo.models.prediction_state_enum import PredictionStateEnum

__NAMESPACE__ = "urn:vpro:media:2009"


@dataclass(kw_only=True)
class PredictionType:
    class Meta:
        name = "predictionType"

    value: str = field()
    state: PredictionStateEnum | None = field(
        default=None,
        metadata={
            "type": "Attribute",
        },
    )
    publish_start: XmlDateTime | None = field(
        default=None,
        metadata={
            "name": "publishStart",
            "type": "Attribute",
        },
    )
    publish_stop: XmlDateTime | None = field(
        default=None,
        metadata={
            "name": "publishStop",
            "type": "Attribute",
        },
    )
