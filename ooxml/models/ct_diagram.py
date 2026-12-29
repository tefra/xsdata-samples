from __future__ import annotations

from dataclasses import dataclass, field

from ooxml.models.ct_relation_table import CtRelationTable
from ooxml.models.st_ext import StExt
from ooxml.models.st_true_false import StTrueFalse

__NAMESPACE__ = "urn:schemas-microsoft-com:office:office"


@dataclass(kw_only=True)
class CtDiagram:
    class Meta:
        name = "CT_Diagram"

    relationtable: CtRelationTable | None = field(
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
    dgmstyle: int | None = field(
        default=None,
        metadata={
            "type": "Attribute",
        },
    )
    autoformat: StTrueFalse | None = field(
        default=None,
        metadata={
            "type": "Attribute",
        },
    )
    reverse: StTrueFalse | None = field(
        default=None,
        metadata={
            "type": "Attribute",
        },
    )
    autolayout: StTrueFalse | None = field(
        default=None,
        metadata={
            "type": "Attribute",
        },
    )
    dgmscalex: int | None = field(
        default=None,
        metadata={
            "type": "Attribute",
        },
    )
    dgmscaley: int | None = field(
        default=None,
        metadata={
            "type": "Attribute",
        },
    )
    dgmfontsize: int | None = field(
        default=None,
        metadata={
            "type": "Attribute",
        },
    )
    constrainbounds: str | None = field(
        default=None,
        metadata={
            "type": "Attribute",
        },
    )
    dgmbasetextscale: int | None = field(
        default=None,
        metadata={
            "type": "Attribute",
        },
    )
