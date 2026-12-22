from __future__ import annotations

from dataclasses import dataclass, field

from siri.models.natural_language_string_structure import (
    NaturalLanguageStringStructure,
)
from siri.models.values_structure import ValuesStructure

__NAMESPACE__ = "http://www.siri.org.uk/siri"


@dataclass(kw_only=True)
class ValueSetStructure:
    """
    Type for a VALUE SET.

    Used to define open classifications of value types. (since SIRI 2.1).

    :ivar value_set_code: Identifier of VALUE SET.
    :ivar class_of_values: Name of Class of values in set.
    :ivar name: Name of set.
    :ivar values: Values in set.
    """

    value_set_code: str = field(
        metadata={
            "name": "ValueSetCode",
            "type": "Element",
            "namespace": "http://www.siri.org.uk/siri",
        }
    )
    class_of_values: str = field(
        metadata={
            "name": "ClassOfValues",
            "type": "Element",
            "namespace": "http://www.siri.org.uk/siri",
        }
    )
    name: NaturalLanguageStringStructure | None = field(
        default=None,
        metadata={
            "name": "Name",
            "type": "Element",
            "namespace": "http://www.siri.org.uk/siri",
        },
    )
    values: ValuesStructure = field(
        metadata={
            "name": "Values",
            "type": "Element",
            "namespace": "http://www.siri.org.uk/siri",
        }
    )
