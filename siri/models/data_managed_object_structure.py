from __future__ import annotations

from dataclasses import dataclass, field

from siri.models.administrative_area_ref_structure import (
    AdministrativeAreaRefStructure,
)
from siri.models.info_links_structure import InfoLinksStructure
from siri.models.versioned_object_structure import VersionedObjectStructure

__NAMESPACE__ = "http://www.ifopt.org.uk/ifopt"


@dataclass(kw_only=True)
class DataManagedObjectStructure(VersionedObjectStructure):
    """
    Abstract Type for DATA MANAGED OBJECT, that is an object that may be
    assigned a RESPONSIBILITY SET dictating a responsible ORGANISATION
    and/or ADMINISTRATIVE ZONE.

    :ivar managed_by_area_ref: ADMINISTRATIVE ZONEthat manages object.
        If absent then manager same as for containing parent of object.
    :ivar info_links: Collection of URL's associated with object.
    """

    managed_by_area_ref: AdministrativeAreaRefStructure | None = field(
        default=None,
        metadata={
            "name": "ManagedByAreaRef",
            "type": "Element",
            "namespace": "http://www.ifopt.org.uk/ifopt",
        },
    )
    info_links: InfoLinksStructure | None = field(
        default=None,
        metadata={
            "name": "InfoLinks",
            "type": "Element",
            "namespace": "http://www.ifopt.org.uk/ifopt",
        },
    )
