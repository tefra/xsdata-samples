from __future__ import annotations

from dataclasses import dataclass, field

from lido.models.object_complex_type import ObjectComplexType
from lido.models.text_complex_type import TextComplexType

__NAMESPACE__ = "http://www.lido-schema.org"


@dataclass(kw_only=True)
class ObjectSetComplexType:
    """
    Defines display and reference elements for an object or work related to
    the object/work in focus.

    :ivar display_object: A display element for a related
        collection,object or work, corresponding to the subsequent
        <ns0:ref xmlns:ns0="http://www.tei-c.org/ns/1.0"
        target="#object">Object</ns0:ref> element.

        Repeated for language variants only.

        - ab: Display Object
        - ab: Free text
    :ivar object_value: A wrapper for identifying information about an
        object or work, including collections, related to the
        object/work in focus.

        May include a weblink.

        Object
    """

    class Meta:
        name = "objectSetComplexType"

    display_object: list[TextComplexType] = field(
        default_factory=list,
        metadata={
            "name": "displayObject",
            "type": "Element",
            "namespace": "http://www.lido-schema.org",
        },
    )
    object_value: ObjectComplexType | None = field(
        default=None,
        metadata={
            "name": "object",
            "type": "Element",
            "namespace": "http://www.lido-schema.org",
        },
    )
