from __future__ import annotations

from dataclasses import dataclass, field
from enum import StrEnum

from nfe.models.tipos_basico_v4_00 import (
    TAmb,
    TCodUfIBGE,
    TMod,
)
from nfe.models.xmldsig_core_schema_v1_01 import Signature

__NAMESPACE__ = "http://www.portalfiscal.inf.br/nfe"


class InfInutxServ(StrEnum):
    INUTILIZAR = "INUTILIZAR"


@dataclass(kw_only=True)
class TInutNFe:
    """
    Tipo Pedido de Inutilização de Numeração da Nota Fiscal Eletrônica.

    :ivar inf_inut: Dados do Pedido de Inutilização de Numeração da Nota
        Fiscal Eletrônica
    :ivar signature:
    :ivar versao:
    """

    inf_inut: TInutNFe.InfInut = field(
        metadata={
            "name": "infInut",
            "type": "Element",
            "namespace": "http://www.portalfiscal.inf.br/nfe",
        }
    )
    signature: Signature = field(
        metadata={
            "name": "Signature",
            "type": "Element",
            "namespace": "http://www.w3.org/2000/09/xmldsig#",
        }
    )
    versao: str = field(
        metadata={
            "type": "Attribute",
            "pattern": r"^(?:4\.00)$",
        }
    )

    @dataclass(kw_only=True)
    class InfInut:
        """
        :ivar tp_amb: Identificação do Ambiente: 1 - Produção 2 -
            Homologação
        :ivar x_serv: Serviço Solicitado
        :ivar c_uf: Código da UF do emitente
        :ivar ano: Ano de inutilização da numeração
        :ivar cnpj: CNPJ do emitente
        :ivar mod: Modelo da NF-e (55, 65 etc.)
        :ivar serie: Série da NF-e
        :ivar n_nfini: Número da NF-e inicial
        :ivar n_nffin: Número da NF-e final
        :ivar x_just: Justificativa do pedido de inutilização
        :ivar id:
        """

        tp_amb: TAmb = field(
            metadata={
                "name": "tpAmb",
                "type": "Element",
                "namespace": "http://www.portalfiscal.inf.br/nfe",
            }
        )
        x_serv: InfInutxServ = field(
            metadata={
                "name": "xServ",
                "type": "Element",
                "namespace": "http://www.portalfiscal.inf.br/nfe",
            }
        )
        c_uf: TCodUfIBGE = field(
            metadata={
                "name": "cUF",
                "type": "Element",
                "namespace": "http://www.portalfiscal.inf.br/nfe",
            }
        )
        ano: str = field(
            metadata={
                "type": "Element",
                "namespace": "http://www.portalfiscal.inf.br/nfe",
                "white_space": "preserve",
                "pattern": r"^(?:[0-9]{2})$",
            }
        )
        cnpj: str = field(
            metadata={
                "name": "CNPJ",
                "type": "Element",
                "namespace": "http://www.portalfiscal.inf.br/nfe",
                "max_length": 14,
                "white_space": "preserve",
                "pattern": r"^(?:[0-9A-Z]{12}[0-9]{2})$",
            }
        )
        mod: TMod = field(
            metadata={
                "type": "Element",
                "namespace": "http://www.portalfiscal.inf.br/nfe",
            }
        )
        serie: str = field(
            metadata={
                "type": "Element",
                "namespace": "http://www.portalfiscal.inf.br/nfe",
                "white_space": "preserve",
                "pattern": r"^(?:0|[1-9]{1}[0-9]{0,2})$",
            }
        )
        n_nfini: str = field(
            metadata={
                "name": "nNFIni",
                "type": "Element",
                "namespace": "http://www.portalfiscal.inf.br/nfe",
                "white_space": "preserve",
                "pattern": r"^(?:[1-9]{1}[0-9]{0,8})$",
            }
        )
        n_nffin: str = field(
            metadata={
                "name": "nNFFin",
                "type": "Element",
                "namespace": "http://www.portalfiscal.inf.br/nfe",
                "white_space": "preserve",
                "pattern": r"^(?:[1-9]{1}[0-9]{0,8})$",
            }
        )
        x_just: str = field(
            metadata={
                "name": "xJust",
                "type": "Element",
                "namespace": "http://www.portalfiscal.inf.br/nfe",
                "min_length": 15,
                "max_length": 255,
                "white_space": "preserve",
                "pattern": r"^(?:[!-ÿ]{1}[ -ÿ]{0,}[!-ÿ]{1}|[!-ÿ]{1})$",
            }
        )
        id: str = field(
            metadata={
                "name": "Id",
                "type": "Attribute",
                "pattern": r"^(?:ID[0-9]{41})$",
                "id": True,
            }
        )


@dataclass(kw_only=True)
class TRetInutNFe:
    """
    Tipo retorno do Pedido de Inutilização de Numeração da Nota Fiscal
    Eletrônica.

    :ivar inf_inut: Dados do Retorno do Pedido de Inutilização de
        Numeração da Nota Fiscal Eletrônica
    :ivar signature:
    :ivar versao:
    """

    inf_inut: TRetInutNFe.InfInut = field(
        metadata={
            "name": "infInut",
            "type": "Element",
            "namespace": "http://www.portalfiscal.inf.br/nfe",
        }
    )
    signature: Signature | None = field(
        default=None,
        metadata={
            "name": "Signature",
            "type": "Element",
            "namespace": "http://www.w3.org/2000/09/xmldsig#",
        },
    )
    versao: str = field(
        metadata={
            "type": "Attribute",
            "pattern": r"^(?:4\.00)$",
        }
    )

    @dataclass(kw_only=True)
    class InfInut:
        """
        :ivar tp_amb: Identificação do Ambiente: 1 - Produção 2 -
            Homologação
        :ivar ver_aplic: Versão do Aplicativo que processou a NF-e
        :ivar c_stat: Código do status da mensagem enviada.
        :ivar x_motivo: Descrição literal do status do serviço
            solicitado.
        :ivar c_uf: Código da UF que atendeu a solicitação
        :ivar ano: Ano de inutilização da numeração
        :ivar cnpj: CNPJ do emitente
        :ivar mod: Modelo da NF-e (55, etc.)
        :ivar serie: Série da NF-e
        :ivar n_nfini: Número da NF-e inicial
        :ivar n_nffin: Número da NF-e final
        :ivar dh_recbto: Data e hora de recebimento, no formato
            AAAA-MM-DDTHH:MM:SS. Deve ser preenchida com data e hora da
            gravação no Banco em caso de Confirmação. Em caso de
            Rejeição, com data e hora do recebimento do Pedido de
            Inutilização.
        :ivar n_prot: Número do Protocolo de Status da NF-e. 1 posição
            (1 – Secretaria de Fazenda Estadual 2 – Receita Federal); 2
            - código da UF - 2 posições ano; 10 seqüencial no ano.
        :ivar id:
        """

        tp_amb: TAmb = field(
            metadata={
                "name": "tpAmb",
                "type": "Element",
                "namespace": "http://www.portalfiscal.inf.br/nfe",
            }
        )
        ver_aplic: str = field(
            metadata={
                "name": "verAplic",
                "type": "Element",
                "namespace": "http://www.portalfiscal.inf.br/nfe",
                "min_length": 1,
                "max_length": 20,
                "white_space": "preserve",
                "pattern": r"^(?:[!-ÿ]{1}[ -ÿ]{0,}[!-ÿ]{1}|[!-ÿ]{1})$",
            }
        )
        c_stat: str = field(
            metadata={
                "name": "cStat",
                "type": "Element",
                "namespace": "http://www.portalfiscal.inf.br/nfe",
                "max_length": 4,
                "white_space": "preserve",
                "pattern": r"^(?:[0-9]{3,4})$",
            }
        )
        x_motivo: str = field(
            metadata={
                "name": "xMotivo",
                "type": "Element",
                "namespace": "http://www.portalfiscal.inf.br/nfe",
                "min_length": 1,
                "max_length": 255,
                "white_space": "preserve",
                "pattern": r"^(?:[!-ÿ]{1}[ -ÿ]{0,}[!-ÿ]{1}|[!-ÿ]{1})$",
            }
        )
        c_uf: TCodUfIBGE = field(
            metadata={
                "name": "cUF",
                "type": "Element",
                "namespace": "http://www.portalfiscal.inf.br/nfe",
            }
        )
        ano: str | None = field(
            default=None,
            metadata={
                "type": "Element",
                "namespace": "http://www.portalfiscal.inf.br/nfe",
                "white_space": "preserve",
                "pattern": r"^(?:[0-9]{2})$",
            },
        )
        cnpj: str | None = field(
            default=None,
            metadata={
                "name": "CNPJ",
                "type": "Element",
                "namespace": "http://www.portalfiscal.inf.br/nfe",
                "max_length": 14,
                "white_space": "preserve",
                "pattern": r"^(?:[0-9A-Z]{12}[0-9]{2})$",
            },
        )
        mod: TMod | None = field(
            default=None,
            metadata={
                "type": "Element",
                "namespace": "http://www.portalfiscal.inf.br/nfe",
            },
        )
        serie: str | None = field(
            default=None,
            metadata={
                "type": "Element",
                "namespace": "http://www.portalfiscal.inf.br/nfe",
                "white_space": "preserve",
                "pattern": r"^(?:0|[1-9]{1}[0-9]{0,2})$",
            },
        )
        n_nfini: str | None = field(
            default=None,
            metadata={
                "name": "nNFIni",
                "type": "Element",
                "namespace": "http://www.portalfiscal.inf.br/nfe",
                "white_space": "preserve",
                "pattern": r"^(?:[1-9]{1}[0-9]{0,8})$",
            },
        )
        n_nffin: str | None = field(
            default=None,
            metadata={
                "name": "nNFFin",
                "type": "Element",
                "namespace": "http://www.portalfiscal.inf.br/nfe",
                "white_space": "preserve",
                "pattern": r"^(?:[1-9]{1}[0-9]{0,8})$",
            },
        )
        dh_recbto: str = field(
            metadata={
                "name": "dhRecbto",
                "type": "Element",
                "namespace": "http://www.portalfiscal.inf.br/nfe",
                "white_space": "preserve",
                "pattern": r"^(?:(((20(([02468][048])|([13579][26]))-02-29))|(20[0-9][0-9])-((((0[1-9])|(1[0-2]))-((0[1-9])|(1\d)|(2[0-8])))|((((0[13578])|(1[02]))-31)|(((0[1,3-9])|(1[0-2]))-(29|30)))))T(20|21|22|23|[0-1]\d):[0-5]\d:[0-5]\d([\-,\+](0[0-9]|10|11):00|([\+](12):00)))$",
            }
        )
        n_prot: str | None = field(
            default=None,
            metadata={
                "name": "nProt",
                "type": "Element",
                "namespace": "http://www.portalfiscal.inf.br/nfe",
                "max_length": 17,
                "white_space": "preserve",
                "pattern": r"^(?:[0-9]{15}|[0-9]{17})$",
            },
        )
        id: str | None = field(
            default=None,
            metadata={
                "name": "Id",
                "type": "Attribute",
                "id": True,
            },
        )


@dataclass(kw_only=True)
class TProcInutNFe:
    """
    Tipo Pedido de inutilzação de númeração de NF-e processado.
    """

    inut_nfe: TInutNFe = field(
        metadata={
            "name": "inutNFe",
            "type": "Element",
            "namespace": "http://www.portalfiscal.inf.br/nfe",
        }
    )
    ret_inut_nfe: TRetInutNFe = field(
        metadata={
            "name": "retInutNFe",
            "type": "Element",
            "namespace": "http://www.portalfiscal.inf.br/nfe",
        }
    )
    versao: str = field(
        metadata={
            "type": "Attribute",
            "pattern": r"^(?:4\.00)$",
        }
    )
