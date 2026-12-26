from __future__ import annotations

from dataclasses import dataclass, field

from sdmx_ml.models.item_type import UserDefinedOperator
from sdmx_ml.models.vtl_definition_scheme_type import VtlDefinitionSchemeType

__NAMESPACE__ = "http://www.sdmx.org/resources/sdmxml/schemas/v3_1/structure"


@dataclass(frozen=True, kw_only=True)
class UserDefinedOperatorSchemeBaseType(VtlDefinitionSchemeType):
    """
    UserDefinedOperatorSchemeBaseType is an abstract base type for the
    UserDefinedOperatorSchemeType.

    It restricts the item types to be only user defined operators.
    """

    choice: tuple[UserDefinedOperator, ...] = field(
        default_factory=tuple,
        metadata={
            "type": "Elements",
            "choices": (
                {
                    "name": "UserDefinedOperator",
                    "type": UserDefinedOperator,
                    "namespace": "http://www.sdmx.org/resources/sdmxml/schemas/v3_1/structure",
                },
            ),
        },
    )
