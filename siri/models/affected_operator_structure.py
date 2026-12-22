from __future__ import annotations

from dataclasses import dataclass, field

from siri.models.extensions_1 import Extensions1
from siri.models.natural_language_string_structure import (
    NaturalLanguageStringStructure,
)
from siri.models.operational_unit_ref_structure import (
    OperationalUnitRefStructure,
)
from siri.models.operator_ref_structure import OperatorRefStructure

__NAMESPACE__ = "http://www.siri.org.uk/siri"


@dataclass(kw_only=True)
class AffectedOperatorStructure:
    """
    Type for Annotated reference to an OPERATOR affected by a SITUATION.

    :ivar operator_ref: Reference to an OPERATOR.
    :ivar operator_name: Public Name of OPERATOR. Can be derived from
        OperatorRef. (Unbounded since SIRI 2.0)
    :ivar operator_short_name: Short Name for OPERATOR. Can be derived
        from OperatorRef. (Unbounded since SIRI 2.0)
    :ivar operational_unit_ref: OPERATIONAL UNIT responsible for
        managing services.
    :ivar extensions:
    """

    operator_ref: OperatorRefStructure | None = field(
        default=None,
        metadata={
            "name": "OperatorRef",
            "type": "Element",
            "namespace": "http://www.siri.org.uk/siri",
        },
    )
    operator_name: list[NaturalLanguageStringStructure] = field(
        default_factory=list,
        metadata={
            "name": "OperatorName",
            "type": "Element",
            "namespace": "http://www.siri.org.uk/siri",
        },
    )
    operator_short_name: list[NaturalLanguageStringStructure] = field(
        default_factory=list,
        metadata={
            "name": "OperatorShortName",
            "type": "Element",
            "namespace": "http://www.siri.org.uk/siri",
        },
    )
    operational_unit_ref: list[OperationalUnitRefStructure] = field(
        default_factory=list,
        metadata={
            "name": "OperationalUnitRef",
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
