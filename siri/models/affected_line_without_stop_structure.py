from __future__ import annotations

from dataclasses import dataclass, field

from siri.models.affected_operator_structure import AffectedOperatorStructure
from siri.models.line_ref import LineRef
from siri.models.published_line_name import PublishedLineName

__NAMESPACE__ = "http://www.siri.org.uk/siri"


@dataclass(kw_only=True)
class AffectedLineWithoutStopStructure:
    """
    Base information about the individual LINEs in the network that are
    affected by a SITUATION.

    If not explicitly overridden, modes and submodes will be defaulted to
    any values present (i) in the AffectedNetwork (ii) in the general
    context.

    :ivar affected_operator: Restricts the affected scope to the
        specified operators of LINEs that are affected by the situation.
        Overrides any value specified for (i) Affected Network (ii)
        General Context.
    :ivar line_ref:
    :ivar published_line_name:
    """

    affected_operator: list[AffectedOperatorStructure] = field(
        default_factory=list,
        metadata={
            "name": "AffectedOperator",
            "type": "Element",
            "namespace": "http://www.siri.org.uk/siri",
        },
    )
    line_ref: LineRef = field(
        metadata={
            "name": "LineRef",
            "type": "Element",
            "namespace": "http://www.siri.org.uk/siri",
        }
    )
    published_line_name: list[PublishedLineName] = field(
        default_factory=list,
        metadata={
            "name": "PublishedLineName",
            "type": "Element",
            "namespace": "http://www.siri.org.uk/siri",
        },
    )
