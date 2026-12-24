from __future__ import annotations

from dataclasses import dataclass

from aixm.models.generic_meta_data_type import GenericMetaDataType

__NAMESPACE__ = "http://www.opengis.net/gml/3.2"


@dataclass(kw_only=True)
class GenericMetaData(GenericMetaDataType):
    class Meta:
        namespace = "http://www.opengis.net/gml/3.2"
