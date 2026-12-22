from __future__ import annotations

from dataclasses import dataclass, field

from siri.models.defaulted_text_structure import DefaultedTextStructure

__NAMESPACE__ = "http://www.siri.org.uk/siri"


@dataclass(kw_only=True)
class RemarkContentStructure:
    """
    :ivar remark: Further remark to passengers, e,g, "For more
        information call xy".
    :ivar remark_priority: Prioritises a remark from the information
        owner's point of view, e.g. usable for sorting or hiding
        individual remarks. 1 = highest priority.
    """

    remark: list[DefaultedTextStructure] = field(
        default_factory=list,
        metadata={
            "name": "Remark",
            "type": "Element",
            "namespace": "http://www.siri.org.uk/siri",
            "min_occurs": 1,
        },
    )
    remark_priority: int | None = field(
        default=None,
        metadata={
            "name": "RemarkPriority",
            "type": "Element",
            "namespace": "http://www.siri.org.uk/siri",
        },
    )
