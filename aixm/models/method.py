from __future__ import annotations

from dataclasses import dataclass

from aixm.models.operation_method_property_type import (
    OperationMethodPropertyType,
)

__NAMESPACE__ = "http://www.opengis.net/gml/3.2"


@dataclass(kw_only=True)
class Method(OperationMethodPropertyType):
    """
    gml:method is an association role to the operation method used by a
    coordinate operation.
    """

    class Meta:
        name = "method"
        namespace = "http://www.opengis.net/gml/3.2"
