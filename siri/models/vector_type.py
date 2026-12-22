from __future__ import annotations

from dataclasses import dataclass

from siri.models.direct_position_type import DirectPositionType

__NAMESPACE__ = "http://www.opengis.net/gml/3.2"


@dataclass(kw_only=True)
class VectorType(DirectPositionType):
    """
    For some applications the components of the position may be adjusted to
    yield a unit vector.
    """
