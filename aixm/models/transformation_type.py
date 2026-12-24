from __future__ import annotations

from dataclasses import dataclass, field

from aixm.models.abstract_general_parameter_value_property_type import (
    IncludesValue,
    ParameterValue2,
    UsesValue,
)
from aixm.models.abstract_general_transformation_type import (
    AbstractGeneralTransformationType,
)
from aixm.models.method import Method
from aixm.models.uses_method import UsesMethod

__NAMESPACE__ = "http://www.opengis.net/gml/3.2"


@dataclass(kw_only=True)
class TransformationType(AbstractGeneralTransformationType):
    uses_method_or_method: UsesMethod | Method | None = field(
        default=None,
        metadata={
            "type": "Elements",
            "choices": (
                {
                    "name": "usesMethod",
                    "type": UsesMethod,
                    "namespace": "http://www.opengis.net/gml/3.2",
                },
                {
                    "name": "method",
                    "type": Method,
                    "namespace": "http://www.opengis.net/gml/3.2",
                },
            ),
        },
    )
    includes_value_or_uses_value_or_parameter_value: list[
        IncludesValue | UsesValue | ParameterValue2
    ] = field(
        default_factory=list,
        metadata={
            "type": "Elements",
            "choices": (
                {
                    "name": "includesValue",
                    "type": IncludesValue,
                    "namespace": "http://www.opengis.net/gml/3.2",
                },
                {
                    "name": "usesValue",
                    "type": UsesValue,
                    "namespace": "http://www.opengis.net/gml/3.2",
                },
                {
                    "name": "parameterValue",
                    "type": ParameterValue2,
                    "namespace": "http://www.opengis.net/gml/3.2",
                },
            ),
        },
    )
