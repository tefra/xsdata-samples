from __future__ import annotations

from dataclasses import dataclass

from lido.models.lido_complex_type import LidoComplexType

__NAMESPACE__ = "http://www.lido-schema.org"


@dataclass(kw_only=True)
class Lido(LidoComplexType):
    """
    - ab: A wrapper for the metadata of an object/work. Used as root for
      OAI-PMH content.
    - ab: Use this element as root for the delivery of content through
      OAI-PMH.
    - ab: Wrapper for an object record
    """

    class Meta:
        name = "lido"
        namespace = "http://www.lido-schema.org"
