from __future__ import annotations

from dataclasses import dataclass, field

from lido.models.place_complex_type import PlaceComplexType
from lido.models.text_complex_type import TextComplexType

__NAMESPACE__ = "http://www.lido-schema.org"


@dataclass(kw_only=True)
class PlaceSetComplexType:
    """
    Defines display and index elements for information about an individual
    place.

    :ivar display_place: A display element for a place, corresponding to
        the subsequent <ns0:ref xmlns:ns0="http://www.tei-c.org/ns/1.0"
        target="#place">Place</ns0:ref> element.

        Repeated for language variants only.

        - ab: Display Place
        - ab: Free text
    :ivar place:

        - ab: A wrapper for identifying and indexing a place.
        - ab: Place
    """

    class Meta:
        name = "placeSetComplexType"

    display_place: list[TextComplexType] = field(
        default_factory=list,
        metadata={
            "name": "displayPlace",
            "type": "Element",
            "namespace": "http://www.lido-schema.org",
        },
    )
    place: PlaceComplexType | None = field(
        default=None,
        metadata={
            "type": "Element",
            "namespace": "http://www.lido-schema.org",
        },
    )
