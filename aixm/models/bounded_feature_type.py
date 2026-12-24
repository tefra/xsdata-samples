from __future__ import annotations

from dataclasses import dataclass, field

from aixm.models.abstract_feature_type import AbstractFeatureType
from aixm.models.bounded_by import BoundedBy

__NAMESPACE__ = "http://www.opengis.net/gml/3.2"


@dataclass(kw_only=True)
class BoundedFeatureType(AbstractFeatureType):
    bounded_by: BoundedBy | None = field(
        metadata={
            "name": "boundedBy",
            "type": "Element",
            "namespace": "http://www.opengis.net/gml/3.2",
            "nillable": True,
        }
    )
