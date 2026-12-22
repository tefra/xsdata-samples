from __future__ import annotations

from dataclasses import dataclass, field

from siri.models.iana_country_tld_enumeration import IanaCountryTldEnumeration

__NAMESPACE__ = "http://www.ifopt.org.uk/ifopt"


@dataclass(kw_only=True)
class CountryRefStructure:
    """
    Type for reference to a Country identifier.
    """

    value: IanaCountryTldEnumeration = field()
