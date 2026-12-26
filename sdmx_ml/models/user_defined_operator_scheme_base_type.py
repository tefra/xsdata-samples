from __future__ import annotations

from dataclasses import dataclass

from sdmx_ml.models.vtl_definition_scheme_type import VtlDefinitionSchemeType

__NAMESPACE__ = "http://www.sdmx.org/resources/sdmxml/schemas/v3_1/structure"


@dataclass(frozen=True, kw_only=True)
class UserDefinedOperatorSchemeBaseType(VtlDefinitionSchemeType):
    """
    UserDefinedOperatorSchemeBaseType is an abstract base type for the
    UserDefinedOperatorSchemeType.

    It restricts the item types to be only user defined operators.
    """
