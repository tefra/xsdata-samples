from __future__ import annotations

from dataclasses import dataclass, field

from sdmx_ml.models.item_type import Ruleset
from sdmx_ml.models.vtl_definition_scheme_type import VtlDefinitionSchemeType

__NAMESPACE__ = "http://www.sdmx.org/resources/sdmxml/schemas/v3_1/structure"


@dataclass(frozen=True, kw_only=True)
class RulesetSchemeBaseType(VtlDefinitionSchemeType):
    """
    RulesetSchemeBaseType is an abstract base type for the
    RulesetSchemeType.

    It restricts the item types to be only rulesets.
    """

    choice: tuple[Ruleset, ...] = field(
        default_factory=tuple,
        metadata={
            "type": "Elements",
            "choices": (
                {
                    "name": "Ruleset",
                    "type": Ruleset,
                    "namespace": "http://www.sdmx.org/resources/sdmxml/schemas/v3_1/structure",
                },
            ),
        },
    )
