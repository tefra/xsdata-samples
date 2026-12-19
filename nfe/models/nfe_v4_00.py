from __future__ import annotations

from dataclasses import dataclass

from nfe.models.leiaute_nfe_v4_00 import TNFe

__NAMESPACE__ = "http://www.portalfiscal.inf.br/nfe"


@dataclass(kw_only=True)
class NFe(TNFe):
    """
    Nota Fiscal Eletrônica.
    """

    class Meta:
        namespace = "http://www.portalfiscal.inf.br/nfe"
