from __future__ import annotations

from dataclasses import dataclass, field

from lido.models.lido_complex_type import LidoComplexType

__NAMESPACE__ = "http://www.lido-schema.org"


@dataclass(kw_only=True)
class LidoWrap:
    """
    - ab: The LIDO root element for the whole document, holding one or
      multiple object/work records.
    - ab: Wrapper for the whole document
    """

    class Meta:
        name = "lidoWrap"
        namespace = "http://www.lido-schema.org"

    lido: list[LidoWrap.Lido] = field(
        default_factory=list,
        metadata={
            "type": "Element",
            "min_occurs": 1,
        },
    )
    relatedencoding: str | None = field(
        default=None,
        metadata={
            "type": "Attribute",
            "namespace": "http://www.lido-schema.org",
        },
    )

    @dataclass(kw_only=True)
    class Lido(LidoComplexType):
        sortorder: int | None = field(
            default=None,
            metadata={
                "type": "Attribute",
                "namespace": "http://www.lido-schema.org",
            },
        )
