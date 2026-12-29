from __future__ import annotations

from dataclasses import dataclass, field

from .alternative_names_rel_structure import AlternativeNamesRelStructure
from .place_version_structure import PlaceVersionStructure
from .private_code_structure import PrivateCodeStructure

__NAMESPACE__ = "http://www.netex.org.uk/netex"


@dataclass(kw_only=True)
class CountryVersionStructure(PlaceVersionStructure):
    """
    Type for a COUNTRY.

    Attributes:
        uic_code: Code given to COUNTRY by UIC.
        alternative_names: Alternative names for COUNTRY.
        principality: ISO Country Subdivision code type, eg GB-WLS,
            GB-SCT, GB-NIR, GB-ENG. +v1.1.
    """

    class Meta:
        name = "Country_VersionStructure"

    uic_code: PrivateCodeStructure | None = field(
        default=None,
        metadata={
            "name": "UicCode",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
        },
    )
    alternative_names: AlternativeNamesRelStructure | None = field(
        default=None,
        metadata={
            "name": "alternativeNames",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
        },
    )
    principality: str | None = field(
        default=None,
        metadata={
            "type": "Attribute",
        },
    )
