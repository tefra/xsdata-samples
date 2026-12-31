from __future__ import annotations

from dataclasses import dataclass, field

from siri.models.image_structure import ImageStructure

__NAMESPACE__ = "http://www.siri.org.uk/siri"


@dataclass(kw_only=True)
class DescriptionGroupImages:
    """
    :ivar image: Image description.
    """

    class Meta:
        global_type = False

    image: list[ImageStructure] = field(
        default_factory=list,
        metadata={
            "name": "Image",
            "type": "Element",
            "namespace": "http://www.siri.org.uk/siri",
            "min_occurs": 1,
        },
    )
