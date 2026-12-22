from __future__ import annotations

from dataclasses import dataclass, field

from siri.models.place_name_structure import PlaceNameStructure

__NAMESPACE__ = "http://www.siri.org.uk/siri"


@dataclass(kw_only=True)
class ViaNameStructure(PlaceNameStructure):
    """
    Type for VIA NAMes structure.

    :ivar via_priority: Relative priority to give to VIA name in
        displays. 1=high. Default is 2. (since SIRI 2.0)
    """

    via_priority: int | None = field(
        default=None,
        metadata={
            "name": "ViaPriority",
            "type": "Element",
            "namespace": "http://www.siri.org.uk/siri",
            "empty_value": "2",
        },
    )
