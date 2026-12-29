from __future__ import annotations

from dataclasses import dataclass, field

from ooxml.models.ct_id_map import CtIdMap
from ooxml.models.ct_regroup_table import CtRegroupTable
from ooxml.models.ct_rules_2 import CtRules2
from ooxml.models.st_ext import StExt

__NAMESPACE__ = "urn:schemas-microsoft-com:office:office"


@dataclass(kw_only=True)
class CtShapeLayout:
    class Meta:
        name = "CT_ShapeLayout"

    idmap: CtIdMap | None = field(
        default=None,
        metadata={
            "type": "Element",
            "namespace": "urn:schemas-microsoft-com:office:office",
        },
    )
    regrouptable: CtRegroupTable | None = field(
        default=None,
        metadata={
            "type": "Element",
            "namespace": "urn:schemas-microsoft-com:office:office",
        },
    )
    rules: CtRules2 | None = field(
        default=None,
        metadata={
            "type": "Element",
            "namespace": "urn:schemas-microsoft-com:office:office",
        },
    )
    ext: StExt | None = field(
        default=None,
        metadata={
            "type": "Attribute",
            "namespace": "urn:schemas-microsoft-com:vml",
        },
    )
