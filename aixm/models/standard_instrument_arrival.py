from __future__ import annotations

from dataclasses import dataclass

from aixm.models.standard_instrument_arrival_type import (
    StandardInstrumentArrivalType,
)

__NAMESPACE__ = "http://www.aixm.aero/schema/5.1.1"


@dataclass(kw_only=True)
class StandardInstrumentArrival(StandardInstrumentArrivalType):
    class Meta:
        namespace = "http://www.aixm.aero/schema/5.1.1"
