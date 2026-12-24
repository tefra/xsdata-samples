from __future__ import annotations

from dataclasses import dataclass, field

from aixm.models.grid_envelope_type import GridEnvelopeType

__NAMESPACE__ = "http://www.opengis.net/gml/3.2"


@dataclass(kw_only=True)
class GridLimitsType:
    grid_envelope: GridEnvelopeType = field(
        metadata={
            "name": "GridEnvelope",
            "type": "Element",
            "namespace": "http://www.opengis.net/gml/3.2",
        }
    )
