from __future__ import annotations

from dataclasses import dataclass, field

from .presentation_structure import PresentationStructure
from .print_presentation_structure import PrintPresentationStructure
from .public_code_structure import PublicCodeStructure
from .zone_version_structure import ZoneVersionStructure

__NAMESPACE__ = "http://www.netex.org.uk/netex"


@dataclass(kw_only=True)
class TariffZoneVersionStructure(ZoneVersionStructure):
    """
    Type for a TARIFF ZONE.

    Attributes:
        presentation: Presentation values to use when rendering ZONE
            such as a colour.
        printed_presentation: Presentation values to use in printed
            material for ZONE such as a colour. +v1.1
        public_code: Public identifier code of TARIFF ZONE. +v2.0
    """

    class Meta:
        name = "TariffZone_VersionStructure"

    presentation: PresentationStructure | None = field(
        default=None,
        metadata={
            "name": "Presentation",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
        },
    )
    printed_presentation: PrintPresentationStructure | None = field(
        default=None,
        metadata={
            "name": "PrintedPresentation",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
        },
    )
    public_code: PublicCodeStructure | None = field(
        default=None,
        metadata={
            "name": "PublicCode",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
        },
    )
