from __future__ import annotations

from enum import StrEnum

__NAMESPACE__ = "http://www.netex.org.uk/netex"


class NameOfClassOrganisationPartRefStructureType(StrEnum):
    CONTROL_CENTRE = "ControlCentre"
    DEPARTMENT = "Department"
    OPERATING_DEPARTMENT = "OperatingDepartment"
    ORGANISATION_PART = "OrganisationPart"
    ORGANISATIONAL_UNIT = "OrganisationalUnit"
