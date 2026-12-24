from __future__ import annotations

from dataclasses import dataclass

from aixm.models.md_maintenance_information_type import (
    MdMaintenanceInformationType,
)

__NAMESPACE__ = "http://www.isotc211.org/2005/gmd"


@dataclass(kw_only=True)
class MdMaintenanceInformation(MdMaintenanceInformationType):
    class Meta:
        name = "MD_MaintenanceInformation"
        namespace = "http://www.isotc211.org/2005/gmd"
