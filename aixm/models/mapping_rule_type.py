from __future__ import annotations

from dataclasses import dataclass, field

from aixm.models.reference_type import ReferenceType

__NAMESPACE__ = "http://www.opengis.net/gml/3.2"


@dataclass(kw_only=True)
class MappingRuleType:
    rule_definition_or_rule_reference: str | ReferenceType | None = field(
        default=None,
        metadata={
            "type": "Elements",
            "choices": (
                {
                    "name": "ruleDefinition",
                    "type": str,
                    "namespace": "http://www.opengis.net/gml/3.2",
                },
                {
                    "name": "ruleReference",
                    "type": ReferenceType,
                    "namespace": "http://www.opengis.net/gml/3.2",
                },
            ),
        },
    )
