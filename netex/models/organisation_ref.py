from __future__ import annotations

from dataclasses import dataclass

from .organisation_ref_structure import OrganisationRefStructure

__NAMESPACE__ = "http://www.netex.org.uk/netex"


@dataclass(kw_only=True)
class OrganisationRef(OrganisationRefStructure):
    """
    DEPRECATED reference to any ORGANISATION meeting the substitutiongroup.
    -v2.0.
    """

    class Meta:
        namespace = "http://www.netex.org.uk/netex"
