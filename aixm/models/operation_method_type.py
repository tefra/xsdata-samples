from __future__ import annotations

from dataclasses import dataclass, field

from aixm.models.abstract_general_operation_parameter_property_type import (
    GeneralOperationParameter,
    IncludesParameter,
    Parameter,
    UsesParameter,
)
from aixm.models.formula import Formula
from aixm.models.formula_citation import FormulaCitation
from aixm.models.identified_object_type import IdentifiedObjectType
from aixm.models.method_formula import MethodFormula
from aixm.models.source_dimensions import SourceDimensions
from aixm.models.target_dimensions import TargetDimensions

__NAMESPACE__ = "http://www.opengis.net/gml/3.2"


@dataclass(kw_only=True)
class OperationMethodType(IdentifiedObjectType):
    formula_citation_or_method_formula_or_formula: (
        FormulaCitation | MethodFormula | Formula | None
    ) = field(
        default=None,
        metadata={
            "type": "Elements",
            "choices": (
                {
                    "name": "formulaCitation",
                    "type": FormulaCitation,
                    "namespace": "http://www.opengis.net/gml/3.2",
                },
                {
                    "name": "methodFormula",
                    "type": MethodFormula,
                    "namespace": "http://www.opengis.net/gml/3.2",
                },
                {
                    "name": "formula",
                    "type": Formula,
                    "namespace": "http://www.opengis.net/gml/3.2",
                },
            ),
        },
    )
    source_dimensions: SourceDimensions | None = field(
        default=None,
        metadata={
            "name": "sourceDimensions",
            "type": "Element",
            "namespace": "http://www.opengis.net/gml/3.2",
        },
    )
    target_dimensions: TargetDimensions | None = field(
        default=None,
        metadata={
            "name": "targetDimensions",
            "type": "Element",
            "namespace": "http://www.opengis.net/gml/3.2",
        },
    )
    choice: list[
        UsesParameter
        | GeneralOperationParameter
        | IncludesParameter
        | Parameter
    ] = field(
        default_factory=list,
        metadata={
            "type": "Elements",
            "choices": (
                {
                    "name": "usesParameter",
                    "type": UsesParameter,
                    "namespace": "http://www.opengis.net/gml/3.2",
                },
                {
                    "name": "generalOperationParameter",
                    "type": GeneralOperationParameter,
                    "namespace": "http://www.opengis.net/gml/3.2",
                },
                {
                    "name": "includesParameter",
                    "type": IncludesParameter,
                    "namespace": "http://www.opengis.net/gml/3.2",
                },
                {
                    "name": "parameter",
                    "type": Parameter,
                    "namespace": "http://www.opengis.net/gml/3.2",
                },
            ),
        },
    )
