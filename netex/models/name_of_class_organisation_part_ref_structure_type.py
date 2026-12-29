from __future__ import annotations

from enum import StrEnum

__NAMESPACE__ = "http://www.netex.org.uk/netex"


class NameOfClassOrganisationPartRefStructureType(StrEnum):
    """
    Type for all concrete EntityStructures that can be referenced from
    OrganisationPart.
    """

    CONTROL_CENTRE = "ControlCentre"
    DEPARTMENT = "Department"
    OPERATING_DEPARTMENT = "OperatingDepartment"
    ORGANISATION_PART = "OrganisationPart"
    ORGANISATIONAL_UNIT = "OrganisationalUnit"
