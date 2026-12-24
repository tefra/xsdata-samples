from __future__ import annotations

from dataclasses import dataclass, field

from datexii.models.activity import Activity
from datexii.models.authority_operation_type_enum_2 import (
    AuthorityOperationTypeEnum2,
)
from datexii.models.extension_type import ExtensionType

__NAMESPACE__ = "http://datex2.eu/schema/3/situation"


@dataclass(kw_only=True)
class AuthorityOperation(Activity):
    authority_operation_type: AuthorityOperationTypeEnum2 = field(
        metadata={
            "name": "authorityOperationType",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/situation",
        }
    )
    authority_operation_extension: ExtensionType | None = field(
        default=None,
        metadata={
            "name": "_authorityOperationExtension",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/situation",
        },
    )
