from __future__ import annotations

from dataclasses import dataclass, field

from .country_ref import CountryRef
from .multilingual_string import MultilingualString
from .place_version_structure import PlaceVersionStructure

__NAMESPACE__ = "http://www.netex.org.uk/netex"


@dataclass(kw_only=True)
class AddressVersionStructure(PlaceVersionStructure):
    """
    Type for an ADDRESS.

    Attributes:
        country_ref:
        country_name: Name of Country, derivable from CountryRef.
    """

    class Meta:
        name = "Address_VersionStructure"

    country_ref: CountryRef | None = field(
        default=None,
        metadata={
            "name": "CountryRef",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
        },
    )
    country_name: MultilingualString | None = field(
        default=None,
        metadata={
            "name": "CountryName",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
        },
    )
