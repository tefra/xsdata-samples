from __future__ import annotations

from dataclasses import dataclass

from aixm.models.feature_property_type import AbstractFeatureCollectionType

__NAMESPACE__ = "http://www.opengis.net/gml/3.2"


@dataclass(kw_only=True)
class AbstractFeatureCollection(AbstractFeatureCollectionType):
    class Meta:
        namespace = "http://www.opengis.net/gml/3.2"
