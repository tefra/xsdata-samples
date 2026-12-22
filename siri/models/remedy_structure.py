from __future__ import annotations

from dataclasses import dataclass, field

from siri.models.extensions_1 import Extensions1
from siri.models.half_open_timestamp_input_range_structure import (
    HalfOpenTimestampInputRangeStructure,
)
from siri.models.natural_language_string_structure import (
    NaturalLanguageStringStructure,
)
from siri.models.remedy_type_enumeration import RemedyTypeEnumeration

__NAMESPACE__ = "http://www.siri.org.uk/siri"


@dataclass(kw_only=True)
class RemedyStructure:
    """
    Description of the remedy to the change of a facility status (mainly
    when it becomes partially or totally anavailable).

    :ivar remedy_type: Type of the remedy (repair/replacement/remove)
    :ivar description: Description of the set up remedy in natural
        language. (Unbounded since SIRI 2.0)
    :ivar remedy_period: Validity period for the remedy
    :ivar extensions:
    """

    remedy_type: RemedyTypeEnumeration | None = field(
        default=None,
        metadata={
            "name": "RemedyType",
            "type": "Element",
            "namespace": "http://www.siri.org.uk/siri",
        },
    )
    description: list[NaturalLanguageStringStructure] = field(
        default_factory=list,
        metadata={
            "name": "Description",
            "type": "Element",
            "namespace": "http://www.siri.org.uk/siri",
        },
    )
    remedy_period: HalfOpenTimestampInputRangeStructure | None = field(
        default=None,
        metadata={
            "name": "RemedyPeriod",
            "type": "Element",
            "namespace": "http://www.siri.org.uk/siri",
        },
    )
    extensions: Extensions1 | None = field(
        default=None,
        metadata={
            "name": "Extensions",
            "type": "Element",
            "namespace": "http://www.siri.org.uk/siri",
        },
    )
