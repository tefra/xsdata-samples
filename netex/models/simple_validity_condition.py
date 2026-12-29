from __future__ import annotations

from dataclasses import dataclass, field
from typing import Any

from .entity_in_version_structure import ValidBetweenVersionStructure

__NAMESPACE__ = "http://www.netex.org.uk/netex"


@dataclass(kw_only=True)
class SimpleValidityCondition(ValidBetweenVersionStructure):
    """
    OPTIMISATION Simple version of a VALIDITY CONDITION used in order to
    characterise a given VERSION of a VERSION FRAME.

    Comprises a simple period.Deprecated.

    Attributes:
        name: Name of VALIDITY CONDITION.
        description: Description of VALIDITY CONDITION.
        conditioned_object_ref: Entity to which condition specifically
            attaches.
        with_condition_ref: CONDITION with which this rule is logically
            ANDed.
        key_list: A list of alternative Key values for an element.
        private_codes: A list of private codes that uniquely identify
            the element. May be used for inter-operating with other
            (legacy) systems. +v2.0
        extensions:
        branding_ref:
        validity_conditions_or_valid_between:
        alternative_texts: Additional Translations of text elements.
        id: Identifier of ENTITY.
    """

    class Meta:
        namespace = "http://www.netex.org.uk/netex"

    name: Any = field(
        init=False,
        default=None,
        metadata={
            "type": "Ignore",
        },
    )
    description: Any = field(
        init=False,
        default=None,
        metadata={
            "type": "Ignore",
        },
    )
    conditioned_object_ref: Any = field(
        init=False,
        default=None,
        metadata={
            "type": "Ignore",
        },
    )
    with_condition_ref: Any = field(
        init=False,
        default=None,
        metadata={
            "type": "Ignore",
        },
    )
    key_list: Any = field(
        init=False,
        default=None,
        metadata={
            "type": "Ignore",
        },
    )
    private_codes: Any = field(
        init=False,
        default=None,
        metadata={
            "type": "Ignore",
        },
    )
    extensions: Any = field(
        init=False,
        default=None,
        metadata={
            "type": "Ignore",
        },
    )
    branding_ref: Any = field(
        init=False,
        default=None,
        metadata={
            "type": "Ignore",
        },
    )
    validity_conditions_or_valid_between: Any = field(
        init=False,
        default=None,
        metadata={
            "type": "Ignore",
        },
    )
    alternative_texts: Any = field(
        init=False,
        default=None,
        metadata={
            "type": "Ignore",
        },
    )
    id: str = field(
        metadata={
            "type": "Attribute",
        }
    )
