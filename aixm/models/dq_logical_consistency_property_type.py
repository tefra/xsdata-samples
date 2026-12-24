from __future__ import annotations

from dataclasses import dataclass, field

from aixm.models.actuate_type import ActuateType
from aixm.models.dq_conceptual_consistency import DqConceptualConsistency
from aixm.models.dq_domain_consistency import DqDomainConsistency
from aixm.models.dq_format_consistency import DqFormatConsistency
from aixm.models.dq_topological_consistency import DqTopologicalConsistency
from aixm.models.nil_reason_enumeration_value import NilReasonEnumerationValue
from aixm.models.show_type import ShowType
from aixm.models.type_type import TypeType

__NAMESPACE__ = "http://www.isotc211.org/2005/gmd"


@dataclass(kw_only=True)
class DqLogicalConsistencyPropertyType:
    class Meta:
        name = "DQ_LogicalConsistency_PropertyType"

    choice: (
        DqConceptualConsistency
        | DqDomainConsistency
        | DqFormatConsistency
        | DqTopologicalConsistency
        | None
    ) = field(
        default=None,
        metadata={
            "type": "Elements",
            "choices": (
                {
                    "name": "DQ_ConceptualConsistency",
                    "type": DqConceptualConsistency,
                    "namespace": "http://www.isotc211.org/2005/gmd",
                },
                {
                    "name": "DQ_DomainConsistency",
                    "type": DqDomainConsistency,
                    "namespace": "http://www.isotc211.org/2005/gmd",
                },
                {
                    "name": "DQ_FormatConsistency",
                    "type": DqFormatConsistency,
                    "namespace": "http://www.isotc211.org/2005/gmd",
                },
                {
                    "name": "DQ_TopologicalConsistency",
                    "type": DqTopologicalConsistency,
                    "namespace": "http://www.isotc211.org/2005/gmd",
                },
            ),
        },
    )
    type_value: TypeType = field(
        init=False,
        default=TypeType.SIMPLE,
        metadata={
            "name": "type",
            "type": "Attribute",
            "namespace": "http://www.w3.org/1999/xlink",
        },
    )
    href: str | None = field(
        default=None,
        metadata={
            "type": "Attribute",
            "namespace": "http://www.w3.org/1999/xlink",
        },
    )
    role: str | None = field(
        default=None,
        metadata={
            "type": "Attribute",
            "namespace": "http://www.w3.org/1999/xlink",
            "min_length": 1,
        },
    )
    arcrole: str | None = field(
        default=None,
        metadata={
            "type": "Attribute",
            "namespace": "http://www.w3.org/1999/xlink",
            "min_length": 1,
        },
    )
    title: str | None = field(
        default=None,
        metadata={
            "type": "Attribute",
            "namespace": "http://www.w3.org/1999/xlink",
        },
    )
    show: ShowType | None = field(
        default=None,
        metadata={
            "type": "Attribute",
            "namespace": "http://www.w3.org/1999/xlink",
        },
    )
    actuate: ActuateType | None = field(
        default=None,
        metadata={
            "type": "Attribute",
            "namespace": "http://www.w3.org/1999/xlink",
        },
    )
    uuidref: str | None = field(
        default=None,
        metadata={
            "type": "Attribute",
        },
    )
    nil_reason: str | NilReasonEnumerationValue | None = field(
        default=None,
        metadata={
            "name": "nilReason",
            "type": "Attribute",
            "namespace": "http://www.isotc211.org/2005/gco",
            "pattern": r"other:\w{2,}",
        },
    )
