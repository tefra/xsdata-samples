from __future__ import annotations

from enum import StrEnum

__NAMESPACE__ = "http://www.netex.org.uk/netex"


class NameOfClassTypeOfOrganisationPartRefStructureType(StrEnum):
    """
    Type for all concrete EntityStructures that can be referenced from
    TypeOfOrganisationPart.
    """

    TYPE_OF_ENTITY = "TypeOfEntity"
    TYPE_OF_ORGANISATION_PART = "TypeOfOrganisationPart"
