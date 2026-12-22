from __future__ import annotations

from dataclasses import dataclass

from siri.models.annotated_destination_structure import (
    AnnotatedDestinationStructure,
)

__NAMESPACE__ = "http://www.siri.org.uk/siri"


@dataclass(kw_only=True)
class Destination(AnnotatedDestinationStructure):
    """
    Description of a DESTINATION.
    """

    class Meta:
        namespace = "http://www.siri.org.uk/siri"
