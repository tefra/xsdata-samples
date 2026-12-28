from __future__ import annotations

from dataclasses import dataclass, field
from enum import StrEnum

from xsdata.models.datatype import XmlDateTime

from nfe.models.tipos_basico_v4_00 import (
    TAmb,
    TCodUfIBGE,
    TCOrgaoIBGE,
)
from nfe.models.xmldsig_core_schema_v1_01 import Signature

__NAMESPACE__ = "http://www.portalfiscal.inf.br/nfe"


class TConsSitNFexServ(StrEnum):
    CONSULTAR = "CONSULTAR"


class TVerConsSitNFe(StrEnum):
    """
    Tipo Versão do Leiaute da Cosulta situação NF-e - 4.00.
    """

    VALUE_4_00 = "4.00"


@dataclass(kw_only=True)
class TConsSitNFe:
    """
    Tipo Pedido de Consulta da Situação Atual da Nota Fiscal Eletrônica.

    :ivar tp_amb: Identificação do Ambiente: 1 - Produção 2 -
        Homologação
    :ivar x_serv: Serviço Solicitado
    :ivar ch_nfe: Chaves de acesso da NF-e, compostas por: UF do
        emitente, AAMM da emissão da NFe, CNPJ do emitente, modelo,
        série e número da NF-e e código numérico + DV.
    :ivar versao:
    """

    tp_amb: TAmb = field(
        metadata={
            "name": "tpAmb",
            "type": "Element",
            "namespace": "http://www.portalfiscal.inf.br/nfe",
        }
    )
    x_serv: TConsSitNFexServ = field(
        metadata={
            "name": "xServ",
            "type": "Element",
            "namespace": "http://www.portalfiscal.inf.br/nfe",
        }
    )
    ch_nfe: str = field(
        metadata={
            "name": "chNFe",
            "type": "Element",
            "namespace": "http://www.portalfiscal.inf.br/nfe",
            "max_length": 44,
            "white_space": "preserve",
            "pattern": r"^(?:[0-9]{6}[0-9A-Z]{12}[0-9]{26})$",
        }
    )
    versao: TVerConsSitNFe = field(
        metadata={
            "type": "Attribute",
        }
    )


@dataclass(kw_only=True)
class TEvento:
    """
    Tipo Evento.
    """

    inf_evento: TEvento.InfEvento = field(
        metadata={
            "name": "infEvento",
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
            "white_space": "preserve",
            "pattern": r"^(?:[1-9]{1}\.[0-9]{2})$",
        }
    )

    @dataclass(kw_only=True)
    class InfEvento:
        """
        :ivar c_orgao: Código do órgão de recepção do Evento. Utilizar a
            Tabela do IBGE extendida, utilizar 90 para identificar o
            Ambiente Nacional
        :ivar tp_amb: Identificação do Ambiente: 1 - Produção 2 -
            Homologação
        :ivar cnpj: CNPJ
        :ivar cpf: CPF
        :ivar ch_nfe: Chave de Acesso da NF-e vinculada ao evento
        :ivar dh_evento: Data e Hora do Evento, formato UTC (AAAA-MM-
            DDThh:mm:ssTZD, onde TZD = +hh:mm ou -hh:mm)
        :ivar tp_evento: Tipo do Evento
        :ivar n_seq_evento: Seqüencial do evento para o mesmo tipo de
            evento.  Para maioria dos eventos será 1, nos casos em que
            possa existir mais de um evento, como é o caso da carta de
            correção, o autor do evento deve numerar de forma
            seqüencial.
        :ivar ver_evento: Versão do Tipo do Evento
        :ivar det_evento: Detalhe Específico do Evento
        :ivar id: Identificador da TAG a ser assinada, a regra de
            formação do Id é: “ID” + tpEvento +  chave da NF-e +
            nSeqEvento
        """

        c_orgao: TCOrgaoIBGE = field(
            metadata={
                "name": "cOrgao",
                "type": "Element",
                "namespace": "http://www.portalfiscal.inf.br/nfe",
            }
        )
        tp_amb: TAmb = field(
            metadata={
                "name": "tpAmb",
                "type": "Element",
                "namespace": "http://www.portalfiscal.inf.br/nfe",
            }
        )
        cnpj: str | None = field(
            default=None,
            metadata={
                "name": "CNPJ",
                "type": "Element",
                "namespace": "http://www.portalfiscal.inf.br/nfe",
                "max_length": 14,
                "white_space": "preserve",
                "pattern": r"^(?:[0-9]{0}|[0-9A-Z]{12}[0-9]{2})$",
            },
        )
        cpf: str | None = field(
            default=None,
            metadata={
                "name": "CPF",
                "type": "Element",
                "namespace": "http://www.portalfiscal.inf.br/nfe",
                "max_length": 11,
                "white_space": "preserve",
                "pattern": r"^(?:[0-9]{11})$",
            },
        )
        ch_nfe: str = field(
            metadata={
                "name": "chNFe",
                "type": "Element",
                "namespace": "http://www.portalfiscal.inf.br/nfe",
                "max_length": 44,
                "white_space": "preserve",
                "pattern": r"^(?:[0-9]{6}[0-9A-Z]{12}[0-9]{26})$",
            }
        )
        dh_evento: str = field(
            metadata={
                "name": "dhEvento",
                "type": "Element",
                "namespace": "http://www.portalfiscal.inf.br/nfe",
                "white_space": "preserve",
                "pattern": r"^(?:(((20(([02468][048])|([13579][26]))-02-29))|(20[0-9][0-9])-((((0[1-9])|(1[0-2]))-((0[1-9])|(1\d)|(2[0-8])))|((((0[13578])|(1[02]))-31)|(((0[1,3-9])|(1[0-2]))-(29|30)))))T(20|21|22|23|[0-1]\d):[0-5]\d:[0-5]\d([\-,\+](0[0-9]|10|11):00|([\+](12):00)))$",
            }
        )
        tp_evento: str = field(
            metadata={
                "name": "tpEvento",
                "type": "Element",
                "namespace": "http://www.portalfiscal.inf.br/nfe",
                "white_space": "preserve",
                "pattern": r"^(?:[0-9]{6})$",
            }
        )
        n_seq_evento: str = field(
            metadata={
                "name": "nSeqEvento",
                "type": "Element",
                "namespace": "http://www.portalfiscal.inf.br/nfe",
                "white_space": "preserve",
                "pattern": r"^(?:[1-9][0-9]{0,1})$",
            }
        )
        ver_evento: str = field(
            metadata={
                "name": "verEvento",
                "type": "Element",
                "namespace": "http://www.portalfiscal.inf.br/nfe",
                "white_space": "preserve",
            }
        )
        det_evento: TEvento.InfEvento.DetEvento = field(
            metadata={
                "name": "detEvento",
                "type": "Element",
                "namespace": "http://www.portalfiscal.inf.br/nfe",
            }
        )
        id: str = field(
            metadata={
                "name": "Id",
                "type": "Attribute",
                "pattern": r"^(?:ID[0-9]{52})$",
                "id": True,
            }
        )

        @dataclass(kw_only=True)
        class DetEvento:
            any_element: list[object] = field(
                default_factory=list,
                metadata={
                    "type": "Wildcard",
                    "namespace": "##any",
                    "process_contents": "skip",
                },
            )
            any_attributes: dict[str, str] = field(
                default_factory=dict,
                metadata={
                    "type": "Attributes",
                    "namespace": "##any",
                },
            )


@dataclass(kw_only=True)
class TProtNFe:
    """
    Tipo Protocolo de status resultado do processamento da NF-e.

    :ivar inf_prot: Dados do protocolo de status
    :ivar signature:
    :ivar versao:
    """

    inf_prot: TProtNFe.InfProt = field(
        metadata={
            "name": "infProt",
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
            "white_space": "preserve",
            "pattern": r"^(?:[1-9]{1}\.[0-9]{2})$",
        }
    )

    @dataclass(kw_only=True)
    class InfProt:
        """
        :ivar tp_amb: Identificação do Ambiente: 1 - Produção 2 -
            Homologação
        :ivar ver_aplic: Versão do Aplicativo que processou a NF-e
        :ivar ch_nfe: Chaves de acesso da NF-e, compostas por: UF do
            emitente, AAMM da emissão da NFe, CNPJ do emitente, modelo,
            série e número da NF-e e código numérico+DV.
        :ivar dh_recbto: Data e hora de processamento, no formato AAAA-
            MM-DDTHH:MM:SS (ou AAAA-MM-DDTHH:MM:SSTZD, de acordo com
            versão). Deve ser preenchida com data e hora da gravação no
            Banco em caso de Confirmação. Em caso de Rejeição, com data
            e hora do recebimento do Lote de NF-e enviado.
        :ivar n_prot: Número do Protocolo de Status da NF-e. 1 posição
            (1 – Secretaria de Fazenda Estadual 2 – Receita Federal); 2
            - códiga da UF - 2 posições ano; 10 seqüencial no ano.
        :ivar dig_val: Digest Value da NF-e processada. Utilizado para
            conferir a integridade da NF-e original.
        :ivar c_stat: Código do status da mensagem enviada.
        :ivar x_motivo: Descrição literal do status do serviço
            solicitado.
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
        ch_nfe: str = field(
            metadata={
                "name": "chNFe",
                "type": "Element",
                "namespace": "http://www.portalfiscal.inf.br/nfe",
                "max_length": 44,
                "white_space": "preserve",
                "pattern": r"^(?:[0-9]{6}[0-9A-Z]{12}[0-9]{26})$",
            }
        )
        dh_recbto: XmlDateTime = field(
            metadata={
                "name": "dhRecbto",
                "type": "Element",
                "namespace": "http://www.portalfiscal.inf.br/nfe",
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
        dig_val: bytes | None = field(
            default=None,
            metadata={
                "name": "digVal",
                "type": "Element",
                "namespace": "http://www.portalfiscal.inf.br/nfe",
                "format": "base64",
            },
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
        id: str | None = field(
            default=None,
            metadata={
                "name": "Id",
                "type": "Attribute",
                "id": True,
            },
        )


@dataclass(kw_only=True)
class TRetCancNFe:
    """
    Tipo retorno Pedido de Cancelamento da Nota Fiscal Eletrônica.

    :ivar inf_canc: Dados do Resultado do Pedido de Cancelamento da Nota
        Fiscal Eletrônica
    :ivar signature:
    :ivar versao:
    """

    inf_canc: TRetCancNFe.InfCanc = field(
        metadata={
            "name": "infCanc",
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
            "white_space": "preserve",
            "pattern": r"^(?:[1-9]{1}\.[0-9]{2})$",
        }
    )

    @dataclass(kw_only=True)
    class InfCanc:
        """
        :ivar tp_amb: Identificação do Ambiente: 1 - Produção 2 -
            Homologação
        :ivar ver_aplic: Versão do Aplicativo que processou o pedido de
            cancelamento
        :ivar c_stat: Código do status da mensagem enviada.
        :ivar x_motivo: Descrição literal do status do serviço
            solicitado.
        :ivar c_uf: código da UF de atendimento
        :ivar ch_nfe: Chaves de acesso da NF-e, compostas por: UF do
            emitente, AAMM da emissão da NFe, CNPJ do emitente, modelo,
            série e número da NF-e e código numérico + DV.
        :ivar dh_recbto: Data e hora de recebimento, no formato AAAA-MM-
            DDTHH:MM:SS. Deve ser preenchida com data e hora da gravação
            no Banco em caso de Confirmação.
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
        ch_nfe: str | None = field(
            default=None,
            metadata={
                "name": "chNFe",
                "type": "Element",
                "namespace": "http://www.portalfiscal.inf.br/nfe",
                "max_length": 44,
                "white_space": "preserve",
                "pattern": r"^(?:[0-9]{6}[0-9A-Z]{12}[0-9]{26})$",
            },
        )
        dh_recbto: XmlDateTime | None = field(
            default=None,
            metadata={
                "name": "dhRecbto",
                "type": "Element",
                "namespace": "http://www.portalfiscal.inf.br/nfe",
            },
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
class TRetEvento:
    """
    Tipo retorno do Evento.
    """

    inf_evento: TRetEvento.InfEvento = field(
        metadata={
            "name": "infEvento",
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
            "white_space": "preserve",
            "pattern": r"^(?:[1-9]{1}\.[0-9]{2})$",
        }
    )

    @dataclass(kw_only=True)
    class InfEvento:
        """
        :ivar tp_amb: Identificação do Ambiente: 1 - Produção 2 -
            Homologação
        :ivar ver_aplic: Versão do Aplicativo que recebeu o Evento
        :ivar c_orgao: Código do órgão de recepção do Evento. Utilizar a
            Tabela do IBGE extendida, utilizar 90 para identificar o
            Ambiente Nacional
        :ivar c_stat: Código do status da registro do Evento
        :ivar x_motivo: Descrição literal do status do registro do
            Evento
        :ivar ch_nfe: Chave de Acesso NF-e vinculada
        :ivar tp_evento: Tipo do Evento vinculado
        :ivar x_evento: Descrição do Evento
        :ivar n_seq_evento: Seqüencial do evento
        :ivar cnpjdest: CNPJ Destinatário
        :ivar cpfdest: CPF Destiantário
        :ivar email_dest: email do destinatário
        :ivar dh_reg_evento: Data e Hora de registro do evento formato
            UTC AAAA-MM-DDTHH:MM:SSTZD
        :ivar n_prot: Número do protocolo de registro do evento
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
        c_orgao: TCOrgaoIBGE = field(
            metadata={
                "name": "cOrgao",
                "type": "Element",
                "namespace": "http://www.portalfiscal.inf.br/nfe",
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
        ch_nfe: str | None = field(
            default=None,
            metadata={
                "name": "chNFe",
                "type": "Element",
                "namespace": "http://www.portalfiscal.inf.br/nfe",
                "max_length": 44,
                "white_space": "preserve",
                "pattern": r"^(?:[0-9]{6}[0-9A-Z]{12}[0-9]{26})$",
            },
        )
        tp_evento: str | None = field(
            default=None,
            metadata={
                "name": "tpEvento",
                "type": "Element",
                "namespace": "http://www.portalfiscal.inf.br/nfe",
                "white_space": "preserve",
                "pattern": r"^(?:[0-9]{6})$",
            },
        )
        x_evento: str | None = field(
            default=None,
            metadata={
                "name": "xEvento",
                "type": "Element",
                "namespace": "http://www.portalfiscal.inf.br/nfe",
                "min_length": 5,
                "max_length": 60,
                "white_space": "preserve",
                "pattern": r"^(?:[!-ÿ]{1}[ -ÿ]{0,}[!-ÿ]{1}|[!-ÿ]{1})$",
            },
        )
        n_seq_evento: str | None = field(
            default=None,
            metadata={
                "name": "nSeqEvento",
                "type": "Element",
                "namespace": "http://www.portalfiscal.inf.br/nfe",
                "white_space": "preserve",
                "pattern": r"^(?:[1-9][0-9]{0,1})$",
            },
        )
        cnpjdest: str | None = field(
            default=None,
            metadata={
                "name": "CNPJDest",
                "type": "Element",
                "namespace": "http://www.portalfiscal.inf.br/nfe",
                "max_length": 14,
                "white_space": "preserve",
                "pattern": r"^(?:[0-9]{0}|[0-9A-Z]{12}[0-9]{2})$",
            },
        )
        cpfdest: str | None = field(
            default=None,
            metadata={
                "name": "CPFDest",
                "type": "Element",
                "namespace": "http://www.portalfiscal.inf.br/nfe",
                "max_length": 11,
                "white_space": "preserve",
                "pattern": r"^(?:[0-9]{11})$",
            },
        )
        email_dest: str | None = field(
            default=None,
            metadata={
                "name": "emailDest",
                "type": "Element",
                "namespace": "http://www.portalfiscal.inf.br/nfe",
                "min_length": 1,
                "max_length": 60,
                "white_space": "preserve",
                "pattern": r"^(?:[!-ÿ]{1}[ -ÿ]{0,}[!-ÿ]{1}|[!-ÿ]{1})$",
            },
        )
        dh_reg_evento: str = field(
            metadata={
                "name": "dhRegEvento",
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
                "pattern": r"^(?:ID[0-9]{15})$",
                "id": True,
            },
        )


@dataclass(kw_only=True)
class TProcEvento:
    """
    Tipo procEvento.
    """

    evento: TEvento = field(
        metadata={
            "type": "Element",
            "namespace": "http://www.portalfiscal.inf.br/nfe",
        }
    )
    ret_evento: TRetEvento = field(
        metadata={
            "name": "retEvento",
            "type": "Element",
            "namespace": "http://www.portalfiscal.inf.br/nfe",
        }
    )
    versao: str = field(
        metadata={
            "type": "Attribute",
            "white_space": "preserve",
            "pattern": r"^(?:[1-9]{1}\.[0-9]{2})$",
        }
    )


@dataclass(kw_only=True)
class TRetConsSitNFe:
    """
    Tipo Retorno de Pedido de Consulta da Situação Atual da Nota Fiscal
    Eletrônica.

    :ivar tp_amb: Identificação do Ambiente: 1 - Produção 2 -
        Homologação
    :ivar ver_aplic: Versão do Aplicativo que processou a NF-e
    :ivar c_stat: Código do status da mensagem enviada.
    :ivar x_motivo: Descrição literal do status do serviço solicitado.
    :ivar c_uf: código da UF de atendimento
    :ivar dh_recbto: AAAA-MM-DDTHH:MM:SSTZD
    :ivar ch_nfe: Chaves de acesso da NF-e consultada
    :ivar prot_nfe: Protocolo de autorização de uso da NF-e
    :ivar ret_canc_nfe: Protocolo de homologação de cancelamento de uso
        da NF-e
    :ivar proc_evento_nfe: Protocolo de registro de evento da NF-e
    :ivar versao:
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
    dh_recbto: str = field(
        metadata={
            "name": "dhRecbto",
            "type": "Element",
            "namespace": "http://www.portalfiscal.inf.br/nfe",
            "white_space": "preserve",
            "pattern": r"^(?:(((20(([02468][048])|([13579][26]))-02-29))|(20[0-9][0-9])-((((0[1-9])|(1[0-2]))-((0[1-9])|(1\d)|(2[0-8])))|((((0[13578])|(1[02]))-31)|(((0[1,3-9])|(1[0-2]))-(29|30)))))T(20|21|22|23|[0-1]\d):[0-5]\d:[0-5]\d([\-,\+](0[0-9]|10|11):00|([\+](12):00)))$",
        }
    )
    ch_nfe: str = field(
        metadata={
            "name": "chNFe",
            "type": "Element",
            "namespace": "http://www.portalfiscal.inf.br/nfe",
            "max_length": 44,
            "white_space": "preserve",
            "pattern": r"^(?:[0-9]{6}[0-9A-Z]{12}[0-9]{26})$",
        }
    )
    prot_nfe: TProtNFe | None = field(
        default=None,
        metadata={
            "name": "protNFe",
            "type": "Element",
            "namespace": "http://www.portalfiscal.inf.br/nfe",
        },
    )
    ret_canc_nfe: TRetCancNFe | None = field(
        default=None,
        metadata={
            "name": "retCancNFe",
            "type": "Element",
            "namespace": "http://www.portalfiscal.inf.br/nfe",
        },
    )
    proc_evento_nfe: list[TProcEvento] = field(
        default_factory=list,
        metadata={
            "name": "procEventoNFe",
            "type": "Element",
            "namespace": "http://www.portalfiscal.inf.br/nfe",
        },
    )
    versao: TVerConsSitNFe = field(
        metadata={
            "type": "Attribute",
        }
    )
