from __future__ import annotations

from dataclasses import dataclass

from nfe.models.leiaute_cons_sit_nfe_v4_00 import TRetConsSitNFe

__NAMESPACE__ = "http://www.portalfiscal.inf.br/nfe"


@dataclass(kw_only=True)
class RetConsSitNFe(TRetConsSitNFe):
    """
    Schema XML de validação do retorno da consulta da situação atual da
    NF-e.
    """

    class Meta:
        name = "retConsSitNFe"
        namespace = "http://www.portalfiscal.inf.br/nfe"
