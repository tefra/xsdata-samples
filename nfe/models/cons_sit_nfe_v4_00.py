from __future__ import annotations

from dataclasses import dataclass

from nfe.models.leiaute_cons_sit_nfe_v4_00 import TConsSitNFe

__NAMESPACE__ = "http://www.portalfiscal.inf.br/nfe"


@dataclass(kw_only=True)
class ConsSitNFe(TConsSitNFe):
    """
    Schema de validação XML dp Pedido de Consulta da Situação Atual da Nota
    Fiscal Eletrônica.
    """

    class Meta:
        name = "consSitNFe"
        namespace = "http://www.portalfiscal.inf.br/nfe"
