from __future__ import annotations

from dataclasses import dataclass, field

from siri.models.info_link_structure_2 import InfoLinkStructure2

__NAMESPACE__ = "http://www.siri.org.uk/siri"


@dataclass(kw_only=True)
class DescriptionGroupInfoLinks:
    """
    :ivar info_link: Hyperlink description.
    """

    class Meta:
        global_type = False

    info_link: list[InfoLinkStructure2] = field(
        default_factory=list,
        metadata={
            "name": "InfoLink",
            "type": "Element",
            "namespace": "http://www.siri.org.uk/siri",
            "min_occurs": 1,
        },
    )
