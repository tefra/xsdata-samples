from __future__ import annotations

from dataclasses import dataclass, field

from travelport.models.meta_data_add import MetaDataAdd
from travelport.models.meta_data_delete import MetaDataDelete
from travelport.models.meta_data_update import MetaDataUpdate

__NAMESPACE__ = "http://www.travelport.com/schema/sharedUprofile_v20_0"


@dataclass(kw_only=True)
class MetaDataModifyCmd:
    """
    Wrapper for a set of modification commands to be applied to this
    profile.
    """

    class Meta:
        namespace = "http://www.travelport.com/schema/sharedUprofile_v20_0"

    meta_data_add: MetaDataAdd | None = field(
        default=None,
        metadata={
            "name": "MetaDataAdd",
            "type": "Element",
        },
    )
    meta_data_update: MetaDataUpdate | None = field(
        default=None,
        metadata={
            "name": "MetaDataUpdate",
            "type": "Element",
        },
    )
    meta_data_delete: MetaDataDelete | None = field(
        default=None,
        metadata={
            "name": "MetaDataDelete",
            "type": "Element",
        },
    )
