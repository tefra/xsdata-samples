from __future__ import annotations

from collections.abc import Sequence
from dataclasses import dataclass, field

from .class_attribute_in_frame import ClassAttributeInFrame

__NAMESPACE__ = "http://www.netex.org.uk/netex"


@dataclass(kw_only=True)
class ClassInFrameGroupAttributes:
    """
    Attributes:
        class_attribute_in_frame: Attribute of Class of ENTITY. This is
            a metaclass that allows services to specify whether an
            attribute for a class must be present in a given frame.
    """

    class Meta:
        global_type = False

    class_attribute_in_frame: Sequence[ClassAttributeInFrame] = field(
        default_factory=list,
        metadata={
            "name": "ClassAttributeInFrame",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
            "min_occurs": 1,
        },
    )
