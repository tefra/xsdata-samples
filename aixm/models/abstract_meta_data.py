from __future__ import annotations

from dataclasses import dataclass

from aixm.models.abstract_meta_data_type import AbstractMetaDataType

__NAMESPACE__ = "http://www.opengis.net/gml/3.2"


@dataclass(kw_only=True)
class AbstractMetaData(AbstractMetaDataType):
    class Meta:
        namespace = "http://www.opengis.net/gml/3.2"
