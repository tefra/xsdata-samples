from __future__ import annotations

from dataclasses import dataclass, field

from .department_ref import DepartmentRef
from .multilingual_string import MultilingualString
from .organisation_part_version_structure import (
    OrganisationPartVersionStructure,
)

__NAMESPACE__ = "http://www.netex.org.uk/netex"


@dataclass(kw_only=True)
class ControlCentreVersionStructure(OrganisationPartVersionStructure):
    """
    Type for CONTROL CENTRE.

    Attributes:
        number: Number used to identify CONTROL CENTRE.
        control_centre_code: Unique alphanumeric identification of
            CONTROL CENTRE used to identify source of request to
            external systems.
        department_ref:
    """

    class Meta:
        name = "ControlCentre_VersionStructure"

    number: int | None = field(
        default=None,
        metadata={
            "name": "Number",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
        },
    )
    control_centre_code: MultilingualString | None = field(
        default=None,
        metadata={
            "name": "ControlCentreCode",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
        },
    )
    department_ref: DepartmentRef | None = field(
        default=None,
        metadata={
            "name": "DepartmentRef",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
        },
    )
