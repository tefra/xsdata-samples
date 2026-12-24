from __future__ import annotations

from dataclasses import dataclass

from aixm.models.abstract_general_operation_parameter_property_type import (
    AbstractGeneralOperationParameterPropertyType,
)

__NAMESPACE__ = "http://www.opengis.net/gml/3.2"


@dataclass(kw_only=True)
class AbstractGeneralOperationParameterRef(
    AbstractGeneralOperationParameterPropertyType
):
    class Meta:
        name = "abstractGeneralOperationParameterRef"
        namespace = "http://www.opengis.net/gml/3.2"
