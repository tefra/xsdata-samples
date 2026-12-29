from __future__ import annotations

from dataclasses import dataclass, field

from .iana_country_tld_enumeration import IanaCountryTldEnumeration

__NAMESPACE__ = "http://www.netex.org.uk/netex"


@dataclass(kw_only=True)
class CountryRefStructure:
    """
    Type for a reference to a Country Identifier.

    Attributes:
        value:
        ref: ISO 3166-1 Two Character country code.
        ref_principality: Iso3166-3 Three character country code
    """

    value: str = field()
    ref: IanaCountryTldEnumeration | None = field(
        default=None,
        metadata={
            "type": "Attribute",
        },
    )
    ref_principality: str | None = field(
        default=None,
        metadata={
            "name": "refPrincipality",
            "type": "Attribute",
        },
    )
