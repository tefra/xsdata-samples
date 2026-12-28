from __future__ import annotations

from dataclasses import dataclass, field
from enum import StrEnum

from nfe.models.dfe_tipos_basicos_v1_00 import (
    TIS,
    TCompraGov,
    TIBSCBSMonoTot,
    TISTot,
    TPgtoVinc,
    TTpCredPresIBSZFM,
    TTribNFe,
)
from nfe.models.leiaute_cons_sit_nfe_v4_00 import TProtNFe
from nfe.models.tipos_basico_v4_00 import (
    TAmb,
    TCodUfIBGE,
    TMod,
    TRSAKeyValueType,
    TUf,
    TUfEmi,
)
from nfe.models.xmldsig_core_schema_v1_01 import Signature

__NAMESPACE__ = "http://www.portalfiscal.inf.br/nfe"


class COFINSAliqCST(StrEnum):
    VALUE_01 = "01"
    VALUE_02 = "02"


class COFINSNTCST(StrEnum):
    VALUE_04 = "04"
    VALUE_05 = "05"
    VALUE_06 = "06"
    VALUE_07 = "07"
    VALUE_08 = "08"
    VALUE_09 = "09"


class COFINSOutrCST(StrEnum):
    VALUE_49 = "49"
    VALUE_50 = "50"
    VALUE_51 = "51"
    VALUE_52 = "52"
    VALUE_53 = "53"
    VALUE_54 = "54"
    VALUE_55 = "55"
    VALUE_56 = "56"
    VALUE_60 = "60"
    VALUE_61 = "61"
    VALUE_62 = "62"
    VALUE_63 = "63"
    VALUE_64 = "64"
    VALUE_65 = "65"
    VALUE_66 = "66"
    VALUE_67 = "67"
    VALUE_70 = "70"
    VALUE_71 = "71"
    VALUE_72 = "72"
    VALUE_73 = "73"
    VALUE_74 = "74"
    VALUE_75 = "75"
    VALUE_98 = "98"
    VALUE_99 = "99"


class COFINSQtdeCST(StrEnum):
    VALUE_03 = "03"


class COFINSSTindSomaCOFINSST(StrEnum):
    VALUE_0 = "0"
    VALUE_1 = "1"


class DItpIntermedio(StrEnum):
    VALUE_1 = "1"
    VALUE_2 = "2"
    VALUE_3 = "3"


class DItpViaTransp(StrEnum):
    VALUE_1 = "1"
    VALUE_2 = "2"
    VALUE_3 = "3"
    VALUE_4 = "4"
    VALUE_5 = "5"
    VALUE_6 = "6"
    VALUE_7 = "7"
    VALUE_8 = "8"
    VALUE_9 = "9"
    VALUE_10 = "10"
    VALUE_11 = "11"
    VALUE_12 = "12"
    VALUE_13 = "13"


class ICMS00CST(StrEnum):
    VALUE_00 = "00"


class ICMS00modBC(StrEnum):
    VALUE_0 = "0"
    VALUE_1 = "1"
    VALUE_2 = "2"
    VALUE_3 = "3"


class ICMS02CST(StrEnum):
    VALUE_02 = "02"


class ICMS10CST(StrEnum):
    VALUE_10 = "10"


class ICMS10modBC(StrEnum):
    VALUE_0 = "0"
    VALUE_1 = "1"
    VALUE_2 = "2"
    VALUE_3 = "3"


class ICMS10modBCST(StrEnum):
    VALUE_0 = "0"
    VALUE_1 = "1"
    VALUE_2 = "2"
    VALUE_3 = "3"
    VALUE_4 = "4"
    VALUE_5 = "5"
    VALUE_6 = "6"


class ICMS10motDesICMSST(StrEnum):
    VALUE_3 = "3"
    VALUE_9 = "9"
    VALUE_12 = "12"


class ICMS15CST(StrEnum):
    VALUE_15 = "15"


class ICMS15motRedAdRem(StrEnum):
    VALUE_1 = "1"
    VALUE_9 = "9"


class ICMS20CST(StrEnum):
    VALUE_20 = "20"


class ICMS20indDeduzDeson(StrEnum):
    VALUE_0 = "0"
    VALUE_1 = "1"


class ICMS20modBC(StrEnum):
    VALUE_0 = "0"
    VALUE_1 = "1"
    VALUE_2 = "2"
    VALUE_3 = "3"


class ICMS20motDesICMS(StrEnum):
    VALUE_3 = "3"
    VALUE_9 = "9"
    VALUE_10 = "10"
    VALUE_11 = "11"
    VALUE_12 = "12"


class ICMS30CST(StrEnum):
    VALUE_30 = "30"


class ICMS30indDeduzDeson(StrEnum):
    VALUE_0 = "0"
    VALUE_1 = "1"


class ICMS30modBCST(StrEnum):
    VALUE_0 = "0"
    VALUE_1 = "1"
    VALUE_2 = "2"
    VALUE_3 = "3"
    VALUE_4 = "4"
    VALUE_5 = "5"
    VALUE_6 = "6"


class ICMS30motDesICMS(StrEnum):
    VALUE_6 = "6"
    VALUE_7 = "7"
    VALUE_9 = "9"


class ICMS40CST(StrEnum):
    VALUE_40 = "40"
    VALUE_41 = "41"
    VALUE_50 = "50"


class ICMS40indDeduzDeson(StrEnum):
    VALUE_0 = "0"
    VALUE_1 = "1"


class ICMS40motDesICMS(StrEnum):
    VALUE_1 = "1"
    VALUE_3 = "3"
    VALUE_4 = "4"
    VALUE_5 = "5"
    VALUE_6 = "6"
    VALUE_7 = "7"
    VALUE_8 = "8"
    VALUE_9 = "9"
    VALUE_10 = "10"
    VALUE_11 = "11"
    VALUE_16 = "16"
    VALUE_90 = "90"


class ICMS51CST(StrEnum):
    VALUE_51 = "51"


class ICMS51modBC(StrEnum):
    VALUE_0 = "0"
    VALUE_1 = "1"
    VALUE_2 = "2"
    VALUE_3 = "3"


class ICMS53CST(StrEnum):
    VALUE_53 = "53"


class ICMS60CST(StrEnum):
    VALUE_60 = "60"


class ICMS61CST(StrEnum):
    VALUE_61 = "61"


class ICMS70CST(StrEnum):
    VALUE_70 = "70"


class ICMS70indDeduzDeson(StrEnum):
    VALUE_0 = "0"
    VALUE_1 = "1"


class ICMS70modBC(StrEnum):
    VALUE_0 = "0"
    VALUE_1 = "1"
    VALUE_2 = "2"
    VALUE_3 = "3"


class ICMS70modBCST(StrEnum):
    VALUE_0 = "0"
    VALUE_1 = "1"
    VALUE_2 = "2"
    VALUE_3 = "3"
    VALUE_4 = "4"
    VALUE_5 = "5"
    VALUE_6 = "6"


class ICMS70motDesICMS(StrEnum):
    VALUE_3 = "3"
    VALUE_9 = "9"
    VALUE_12 = "12"


class ICMS70motDesICMSST(StrEnum):
    VALUE_3 = "3"
    VALUE_9 = "9"
    VALUE_12 = "12"


class ICMS90CST(StrEnum):
    VALUE_90 = "90"


class ICMS90indDeduzDeson(StrEnum):
    VALUE_0 = "0"
    VALUE_1 = "1"


class ICMS90modBC(StrEnum):
    VALUE_0 = "0"
    VALUE_1 = "1"
    VALUE_2 = "2"
    VALUE_3 = "3"


class ICMS90modBCST(StrEnum):
    VALUE_0 = "0"
    VALUE_1 = "1"
    VALUE_2 = "2"
    VALUE_3 = "3"
    VALUE_4 = "4"
    VALUE_5 = "5"
    VALUE_6 = "6"


class ICMS90motDesICMS(StrEnum):
    VALUE_3 = "3"
    VALUE_9 = "9"
    VALUE_12 = "12"


class ICMS90motDesICMSST(StrEnum):
    VALUE_3 = "3"
    VALUE_9 = "9"
    VALUE_12 = "12"


class ICMSPartCST(StrEnum):
    VALUE_10 = "10"
    VALUE_20 = "20"
    VALUE_90 = "90"


class ICMSPartindDeduzDeson(StrEnum):
    VALUE_0 = "0"
    VALUE_1 = "1"


class ICMSPartmodBC(StrEnum):
    VALUE_0 = "0"
    VALUE_1 = "1"
    VALUE_2 = "2"
    VALUE_3 = "3"


class ICMSPartmodBCST(StrEnum):
    VALUE_0 = "0"
    VALUE_1 = "1"
    VALUE_2 = "2"
    VALUE_3 = "3"
    VALUE_4 = "4"
    VALUE_5 = "5"
    VALUE_6 = "6"


class ICMSPartmotDesICMS(StrEnum):
    VALUE_9 = "9"
    VALUE_10 = "10"
    VALUE_11 = "11"


class ICMSSN101CSOSN(StrEnum):
    VALUE_101 = "101"


class ICMSSN102CSOSN(StrEnum):
    VALUE_102 = "102"
    VALUE_103 = "103"
    VALUE_300 = "300"
    VALUE_400 = "400"


class ICMSSN201CSOSN(StrEnum):
    VALUE_201 = "201"


class ICMSSN201modBCST(StrEnum):
    VALUE_0 = "0"
    VALUE_1 = "1"
    VALUE_2 = "2"
    VALUE_3 = "3"
    VALUE_4 = "4"
    VALUE_5 = "5"
    VALUE_6 = "6"


class ICMSSN202CSOSN(StrEnum):
    VALUE_202 = "202"
    VALUE_203 = "203"


class ICMSSN202modBCST(StrEnum):
    VALUE_0 = "0"
    VALUE_1 = "1"
    VALUE_2 = "2"
    VALUE_3 = "3"
    VALUE_4 = "4"
    VALUE_5 = "5"
    VALUE_6 = "6"


class ICMSSN500CSOSN(StrEnum):
    VALUE_500 = "500"


class ICMSSN900CSOSN(StrEnum):
    VALUE_900 = "900"


class ICMSSN900modBC(StrEnum):
    VALUE_0 = "0"
    VALUE_1 = "1"
    VALUE_2 = "2"
    VALUE_3 = "3"


class ICMSSN900modBCST(StrEnum):
    VALUE_0 = "0"
    VALUE_1 = "1"
    VALUE_2 = "2"
    VALUE_3 = "3"
    VALUE_4 = "4"
    VALUE_5 = "5"
    VALUE_6 = "6"


class ICMSSTCST(StrEnum):
    VALUE_41 = "41"
    VALUE_60 = "60"


class ICMSUFDestpICMSInter(StrEnum):
    VALUE_4_00 = "4.00"
    VALUE_7_00 = "7.00"
    VALUE_12_00 = "12.00"


class IPINTCST(StrEnum):
    VALUE_01 = "01"
    VALUE_02 = "02"
    VALUE_03 = "03"
    VALUE_04 = "04"
    VALUE_05 = "05"
    VALUE_51 = "51"
    VALUE_52 = "52"
    VALUE_53 = "53"
    VALUE_54 = "54"
    VALUE_55 = "55"


class IPITribCST(StrEnum):
    VALUE_00 = "00"
    VALUE_49 = "49"
    VALUE_50 = "50"
    VALUE_99 = "99"


class ISSQNindISS(StrEnum):
    VALUE_1 = "1"
    VALUE_2 = "2"
    VALUE_3 = "3"
    VALUE_4 = "4"
    VALUE_5 = "5"
    VALUE_6 = "6"
    VALUE_7 = "7"


class ISSQNindIncentivo(StrEnum):
    VALUE_1 = "1"
    VALUE_2 = "2"


class ISSQNtotcRegTrib(StrEnum):
    VALUE_1 = "1"
    VALUE_2 = "2"
    VALUE_3 = "3"
    VALUE_4 = "4"
    VALUE_5 = "5"
    VALUE_6 = "6"


class PISAliqCST(StrEnum):
    VALUE_01 = "01"
    VALUE_02 = "02"


class PISNTCST(StrEnum):
    VALUE_04 = "04"
    VALUE_05 = "05"
    VALUE_06 = "06"
    VALUE_07 = "07"
    VALUE_08 = "08"
    VALUE_09 = "09"


class PISOutrCST(StrEnum):
    VALUE_49 = "49"
    VALUE_50 = "50"
    VALUE_51 = "51"
    VALUE_52 = "52"
    VALUE_53 = "53"
    VALUE_54 = "54"
    VALUE_55 = "55"
    VALUE_56 = "56"
    VALUE_60 = "60"
    VALUE_61 = "61"
    VALUE_62 = "62"
    VALUE_63 = "63"
    VALUE_64 = "64"
    VALUE_65 = "65"
    VALUE_66 = "66"
    VALUE_67 = "67"
    VALUE_70 = "70"
    VALUE_71 = "71"
    VALUE_72 = "72"
    VALUE_73 = "73"
    VALUE_74 = "74"
    VALUE_75 = "75"
    VALUE_98 = "98"
    VALUE_99 = "99"


class PISQtdeCST(StrEnum):
    VALUE_03 = "03"


class PISSTindSomaPISST(StrEnum):
    VALUE_0 = "0"
    VALUE_1 = "1"


class TEnderEmicPais(StrEnum):
    VALUE_1058 = "1058"


class TEnderEmixPais(StrEnum):
    BRASIL = "Brasil"
    BRASIL_1 = "BRASIL"


class TEnviNFeindSinc(StrEnum):
    VALUE_0 = "0"
    VALUE_1 = "1"


class TFinNFe(StrEnum):
    """
    Tipo Finalidade da NF-e (1=Normal; 2=Complementar; 3=Ajuste;
    4=Devolução/Retorno).
    """

    VALUE_1 = "1"
    VALUE_2 = "2"
    VALUE_3 = "3"
    VALUE_4 = "4"
    VALUE_5 = "5"
    VALUE_6 = "6"


@dataclass(kw_only=True)
class TInfRespTec:
    """
    Grupo de informações do responsável técnico pelo sistema de emissão de
    DF-e.

    :ivar cnpj: CNPJ
    :ivar x_contato: Informar o nome da pessoa a ser contatada na
        empresa desenvolvedora do sistema utilizado na emissão do
        documento fiscal eletrônico.
    :ivar email: Informar o e-mail da pessoa a ser contatada na empresa
        desenvolvedora do sistema.
    :ivar fone: Informar o telefone da pessoa a ser contatada na empresa
        desenvolvedora do sistema. Preencher com o Código DDD + número
        do telefone.
    :ivar id_csrt: Identificador do CSRT utilizado para montar o hash do
        CSRT
    :ivar hash_csrt: O hashCSRT é o resultado da função hash (SHA-1 –
        Base64) do CSRT fornecido pelo fisco mais a Chave de Acesso da
        NFe.
    """

    cnpj: str = field(
        metadata={
            "name": "CNPJ",
            "type": "Element",
            "namespace": "http://www.portalfiscal.inf.br/nfe",
            "max_length": 14,
            "white_space": "preserve",
            "pattern": r"^(?:[0-9]{0}|[0-9A-Z]{12}[0-9]{2})$",
        }
    )
    x_contato: str = field(
        metadata={
            "name": "xContato",
            "type": "Element",
            "namespace": "http://www.portalfiscal.inf.br/nfe",
            "min_length": 2,
            "max_length": 60,
            "white_space": "preserve",
            "pattern": r"^(?:[!-ÿ]{1}[ -ÿ]{0,}[!-ÿ]{1}|[!-ÿ]{1})$",
        }
    )
    email: str = field(
        metadata={
            "type": "Element",
            "namespace": "http://www.portalfiscal.inf.br/nfe",
            "min_length": 6,
            "max_length": 60,
            "white_space": "preserve",
            "pattern": r"^(?:[!-ÿ]{1}[ -ÿ]{0,}[!-ÿ]{1}|[!-ÿ]{1})$",
        }
    )
    fone: str = field(
        metadata={
            "type": "Element",
            "namespace": "http://www.portalfiscal.inf.br/nfe",
            "white_space": "preserve",
            "pattern": r"^(?:[0-9]{6,14})$",
        }
    )
    id_csrt: str | None = field(
        default=None,
        metadata={
            "name": "idCSRT",
            "type": "Element",
            "namespace": "http://www.portalfiscal.inf.br/nfe",
            "white_space": "preserve",
            "pattern": r"^(?:[0-9]{2})$",
        },
    )
    hash_csrt: bytes | None = field(
        default=None,
        metadata={
            "name": "hashCSRT",
            "type": "Element",
            "namespace": "http://www.portalfiscal.inf.br/nfe",
            "length": 20,
            "format": "base64",
        },
    )


class TProcEmi(StrEnum):
    """
    Tipo processo de emissão da NF-e.
    """

    VALUE_0 = "0"
    VALUE_1 = "1"
    VALUE_2 = "2"
    VALUE_3 = "3"
    VALUE_4 = "4"


class TTpNFCredito(StrEnum):
    """
    Tipo de Nota de Crédito: 01=Multa e juros; 02=Apropriação de crédito
    presumido de IBS sobre o saldo devedor na ZFM (art. 450, § 1º, LC
    214/25); 03=Retorno por recusa na entrega ou por não localização do
    destinatário na tentativa de entrega; 04=Redução de valores;
    05=Transferência de crédito na sucessão; 06=Retorno por recusa parcial
    na entrega;.
    """

    VALUE_01 = "01"
    VALUE_02 = "02"
    VALUE_03 = "03"
    VALUE_04 = "04"
    VALUE_05 = "05"
    VALUE_06 = "06"


class TTpNFDebito(StrEnum):
    """
    Tipo de Nota de Débito: 01=Transferência de créditos para Cooperativas;
    02=Anulação de Crédito por Saídas Imunes/Isentas; 03=Débitos de notas
    fiscais não processadas na apuração; 04=Multa e juros; 05=Transferência
    de crédito na sucessão; 06=Pagamento antecipado; 07=Perda em estoque
    (Perecimento, Perda, Furto, Roubo); 08=Desenquadramento do SN;.
    """

    VALUE_01 = "01"
    VALUE_02 = "02"
    VALUE_03 = "03"
    VALUE_04 = "04"
    VALUE_05 = "05"
    VALUE_06 = "06"
    VALUE_07 = "07"
    VALUE_08 = "08"


class Torig(StrEnum):
    """
    Tipo Origem da mercadoria CST ICMS origem da mercadoria: 0-Nacional
    exceto as indicadas nos códigos 3, 4, 5 e 8;1-Estrangeira - Importação
    direta; 2-Estrangeira - Adquirida no mercado interno; 3-Nacional,
    conteudo superior 40% e inferior ou igual a 70%; 4-Nacional, processos
    produtivos básicos; 5-Nacional, conteudo inferior 40%; 6-Estrangeira -
    Importação direta, com similar nacional, lista CAMEX; 7-Estrangeira -
    mercado interno, sem simular,lista CAMEX;8-Nacional, Conteúdo de
    Importação superior a 70%.
    """

    VALUE_0 = "0"
    VALUE_1 = "1"
    VALUE_2 = "2"
    VALUE_3 = "3"
    VALUE_4 = "4"
    VALUE_5 = "5"
    VALUE_6 = "6"
    VALUE_7 = "7"
    VALUE_8 = "8"


class ArmatpArma(StrEnum):
    VALUE_0 = "0"
    VALUE_1 = "1"


class CardtpIntegra(StrEnum):
    VALUE_1 = "1"
    VALUE_2 = "2"


class DestindIEDest(StrEnum):
    VALUE_1 = "1"
    VALUE_2 = "2"
    VALUE_9 = "9"


class DetPagindPag(StrEnum):
    VALUE_0 = "0"
    VALUE_1 = "1"


class EmitCRT(StrEnum):
    VALUE_1 = "1"
    VALUE_2 = "2"
    VALUE_3 = "3"
    VALUE_4 = "4"


class EmittpRegimeIBSCBS(StrEnum):
    VALUE_1 = "1"
    VALUE_2 = "2"
    VALUE_3 = "3"
    VALUE_4 = "4"


class GuiaTransitotpGuia(StrEnum):
    VALUE_1 = "1"
    VALUE_2 = "2"
    VALUE_3 = "3"
    VALUE_4 = "4"
    VALUE_5 = "5"
    VALUE_6 = "6"
    VALUE_7 = "7"


class IdeidDest(StrEnum):
    VALUE_1 = "1"
    VALUE_2 = "2"
    VALUE_3 = "3"


class IdeindFinal(StrEnum):
    VALUE_0 = "0"
    VALUE_1 = "1"


class IdeindIntermed(StrEnum):
    VALUE_0 = "0"
    VALUE_1 = "1"


class IdeindPres(StrEnum):
    VALUE_0 = "0"
    VALUE_1 = "1"
    VALUE_2 = "2"
    VALUE_3 = "3"
    VALUE_4 = "4"
    VALUE_5 = "5"
    VALUE_9 = "9"


class IdetpEmis(StrEnum):
    VALUE_1 = "1"
    VALUE_2 = "2"
    VALUE_3 = "3"
    VALUE_4 = "4"
    VALUE_5 = "5"
    VALUE_6 = "6"
    VALUE_7 = "7"
    VALUE_9 = "9"


class IdetpImp(StrEnum):
    VALUE_0 = "0"
    VALUE_1 = "1"
    VALUE_2 = "2"
    VALUE_3 = "3"
    VALUE_4 = "4"
    VALUE_5 = "5"
    VALUE_6 = "6"


class IdetpNF(StrEnum):
    VALUE_0 = "0"
    VALUE_1 = "1"


class OrigCombindImport(StrEnum):
    VALUE_0 = "0"
    VALUE_1 = "1"


class ProcRefindProc(StrEnum):
    VALUE_0 = "0"
    VALUE_1 = "1"
    VALUE_2 = "2"
    VALUE_3 = "3"
    VALUE_4 = "4"
    VALUE_9 = "9"


class ProcReftpAto(StrEnum):
    VALUE_08 = "08"
    VALUE_10 = "10"
    VALUE_12 = "12"
    VALUE_14 = "14"
    VALUE_15 = "15"


class ProdcAtivSN(StrEnum):
    VALUE_01 = "01"
    VALUE_02 = "02"
    VALUE_03 = "03"
    VALUE_04 = "04"
    VALUE_90 = "90"


class ProdindBemMovelUsado(StrEnum):
    VALUE_1 = "1"


class ProdindEscala(StrEnum):
    S = "S"
    N = "N"


class ProdindTot(StrEnum):
    VALUE_0 = "0"
    VALUE_1 = "1"


class RefECFmod(StrEnum):
    VALUE_2_B = "2B"
    VALUE_2_C = "2C"
    VALUE_2_D = "2D"


class RefNFPmod(StrEnum):
    VALUE_01 = "01"
    VALUE_04 = "04"


class RefNFmod(StrEnum):
    VALUE_01 = "01"
    VALUE_02 = "02"


class TranspmodFrete(StrEnum):
    VALUE_0 = "0"
    VALUE_1 = "1"
    VALUE_2 = "2"
    VALUE_3 = "3"
    VALUE_4 = "4"
    VALUE_9 = "9"


class VeicProdVIN(StrEnum):
    R = "R"
    N = "N"


class VeicProdcondVeic(StrEnum):
    VALUE_1 = "1"
    VALUE_2 = "2"
    VALUE_3 = "3"


class VeicProdtpOp(StrEnum):
    VALUE_0 = "0"
    VALUE_1 = "1"
    VALUE_2 = "2"
    VALUE_3 = "3"


class VeicProdtpRest(StrEnum):
    VALUE_0 = "0"
    VALUE_1 = "1"
    VALUE_2 = "2"
    VALUE_3 = "3"
    VALUE_4 = "4"
    VALUE_9 = "9"


@dataclass(kw_only=True)
class TConsReciNFe:
    """
    Tipo Pedido de Consulta do Recido do Lote de Notas Fiscais Eletrônicas.

    :ivar tp_amb: Identificação do Ambiente: 1 - Produção 2 -
        Homologação
    :ivar n_rec: Número do Recibo
    :ivar versao:
    """

    tp_amb: TAmb = field(
        metadata={
            "name": "tpAmb",
            "type": "Element",
            "namespace": "http://www.portalfiscal.inf.br/nfe",
        }
    )
    n_rec: str = field(
        metadata={
            "name": "nRec",
            "type": "Element",
            "namespace": "http://www.portalfiscal.inf.br/nfe",
            "max_length": 15,
            "white_space": "preserve",
            "pattern": r"^(?:[0-9]{15})$",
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
class TEnderEmi:
    """
    Tipo Dados do Endereço do Emitente // 24/10/08 - desmembrado / tamanho
    mínimo.

    :ivar x_lgr: Logradouro
    :ivar nro: Número
    :ivar x_cpl: Complemento
    :ivar x_bairro: Bairro
    :ivar c_mun: Código do município
    :ivar x_mun: Nome do município
    :ivar uf: Sigla da UF
    :ivar cep: CEP - NT 2011/004
    :ivar c_pais: Código do país
    :ivar x_pais: Nome do país
    :ivar fone: Preencher com Código DDD + número do telefone (v.2.0)
    """

    x_lgr: str = field(
        metadata={
            "name": "xLgr",
            "type": "Element",
            "namespace": "http://www.portalfiscal.inf.br/nfe",
            "min_length": 2,
            "max_length": 60,
            "white_space": "preserve",
            "pattern": r"^(?:[!-ÿ]{1}[ -ÿ]{0,}[!-ÿ]{1}|[!-ÿ]{1})$",
        }
    )
    nro: str = field(
        metadata={
            "type": "Element",
            "namespace": "http://www.portalfiscal.inf.br/nfe",
            "min_length": 1,
            "max_length": 60,
            "white_space": "preserve",
            "pattern": r"^(?:[!-ÿ]{1}[ -ÿ]{0,}[!-ÿ]{1}|[!-ÿ]{1})$",
        }
    )
    x_cpl: str | None = field(
        default=None,
        metadata={
            "name": "xCpl",
            "type": "Element",
            "namespace": "http://www.portalfiscal.inf.br/nfe",
            "min_length": 1,
            "max_length": 60,
            "white_space": "preserve",
            "pattern": r"^(?:[!-ÿ]{1}[ -ÿ]{0,}[!-ÿ]{1}|[!-ÿ]{1})$",
        },
    )
    x_bairro: str = field(
        metadata={
            "name": "xBairro",
            "type": "Element",
            "namespace": "http://www.portalfiscal.inf.br/nfe",
            "min_length": 2,
            "max_length": 60,
            "white_space": "preserve",
            "pattern": r"^(?:[!-ÿ]{1}[ -ÿ]{0,}[!-ÿ]{1}|[!-ÿ]{1})$",
        }
    )
    c_mun: str = field(
        metadata={
            "name": "cMun",
            "type": "Element",
            "namespace": "http://www.portalfiscal.inf.br/nfe",
            "white_space": "preserve",
            "pattern": r"^(?:[0-9]{7})$",
        }
    )
    x_mun: str = field(
        metadata={
            "name": "xMun",
            "type": "Element",
            "namespace": "http://www.portalfiscal.inf.br/nfe",
            "min_length": 2,
            "max_length": 60,
            "white_space": "preserve",
            "pattern": r"^(?:[!-ÿ]{1}[ -ÿ]{0,}[!-ÿ]{1}|[!-ÿ]{1})$",
        }
    )
    uf: TUfEmi = field(
        metadata={
            "name": "UF",
            "type": "Element",
            "namespace": "http://www.portalfiscal.inf.br/nfe",
        }
    )
    cep: str = field(
        metadata={
            "name": "CEP",
            "type": "Element",
            "namespace": "http://www.portalfiscal.inf.br/nfe",
            "white_space": "preserve",
            "pattern": r"^(?:[0-9]{8})$",
        }
    )
    c_pais: TEnderEmicPais | None = field(
        default=None,
        metadata={
            "name": "cPais",
            "type": "Element",
            "namespace": "http://www.portalfiscal.inf.br/nfe",
        },
    )
    x_pais: TEnderEmixPais | None = field(
        default=None,
        metadata={
            "name": "xPais",
            "type": "Element",
            "namespace": "http://www.portalfiscal.inf.br/nfe",
        },
    )
    fone: str | None = field(
        default=None,
        metadata={
            "type": "Element",
            "namespace": "http://www.portalfiscal.inf.br/nfe",
            "white_space": "preserve",
            "pattern": r"^(?:[0-9]{6,14})$",
        },
    )


@dataclass(kw_only=True)
class TEndereco:
    """
    Tipo Dados do Endereço // 24/10/08 - tamanho mínimo.

    :ivar x_lgr: Logradouro
    :ivar nro: Número
    :ivar x_cpl: Complemento
    :ivar x_bairro: Bairro
    :ivar c_mun: Código do município (utilizar a tabela do IBGE),
        informar 9999999 para operações com o exterior.
    :ivar x_mun: Nome do município, informar EXTERIOR para operações com
        o exterior.
    :ivar uf: Sigla da UF, informar EX para operações com o exterior.
    :ivar cep: CEP
    :ivar c_pais: Código de Pais
    :ivar x_pais: Nome do país
    :ivar fone: Telefone, preencher com Código DDD + número do telefone
        , nas operações com exterior é permtido informar o código do
        país + código da localidade + número do telefone
    """

    x_lgr: str = field(
        metadata={
            "name": "xLgr",
            "type": "Element",
            "namespace": "http://www.portalfiscal.inf.br/nfe",
            "min_length": 2,
            "max_length": 60,
            "white_space": "preserve",
            "pattern": r"^(?:[!-ÿ]{1}[ -ÿ]{0,}[!-ÿ]{1}|[!-ÿ]{1})$",
        }
    )
    nro: str = field(
        metadata={
            "type": "Element",
            "namespace": "http://www.portalfiscal.inf.br/nfe",
            "min_length": 1,
            "max_length": 60,
            "white_space": "preserve",
            "pattern": r"^(?:[!-ÿ]{1}[ -ÿ]{0,}[!-ÿ]{1}|[!-ÿ]{1})$",
        }
    )
    x_cpl: str | None = field(
        default=None,
        metadata={
            "name": "xCpl",
            "type": "Element",
            "namespace": "http://www.portalfiscal.inf.br/nfe",
            "min_length": 1,
            "max_length": 60,
            "white_space": "preserve",
            "pattern": r"^(?:[!-ÿ]{1}[ -ÿ]{0,}[!-ÿ]{1}|[!-ÿ]{1})$",
        },
    )
    x_bairro: str = field(
        metadata={
            "name": "xBairro",
            "type": "Element",
            "namespace": "http://www.portalfiscal.inf.br/nfe",
            "min_length": 2,
            "max_length": 60,
            "white_space": "preserve",
            "pattern": r"^(?:[!-ÿ]{1}[ -ÿ]{0,}[!-ÿ]{1}|[!-ÿ]{1})$",
        }
    )
    c_mun: str = field(
        metadata={
            "name": "cMun",
            "type": "Element",
            "namespace": "http://www.portalfiscal.inf.br/nfe",
            "white_space": "preserve",
            "pattern": r"^(?:[0-9]{7})$",
        }
    )
    x_mun: str = field(
        metadata={
            "name": "xMun",
            "type": "Element",
            "namespace": "http://www.portalfiscal.inf.br/nfe",
            "min_length": 2,
            "max_length": 60,
            "white_space": "preserve",
            "pattern": r"^(?:[!-ÿ]{1}[ -ÿ]{0,}[!-ÿ]{1}|[!-ÿ]{1})$",
        }
    )
    uf: TUf = field(
        metadata={
            "name": "UF",
            "type": "Element",
            "namespace": "http://www.portalfiscal.inf.br/nfe",
        }
    )
    cep: str | None = field(
        default=None,
        metadata={
            "name": "CEP",
            "type": "Element",
            "namespace": "http://www.portalfiscal.inf.br/nfe",
            "white_space": "preserve",
            "pattern": r"^(?:[0-9]{8})$",
        },
    )
    c_pais: str | None = field(
        default=None,
        metadata={
            "name": "cPais",
            "type": "Element",
            "namespace": "http://www.portalfiscal.inf.br/nfe",
            "white_space": "preserve",
            "pattern": r"^(?:[0-9]{1,4})$",
        },
    )
    x_pais: str | None = field(
        default=None,
        metadata={
            "name": "xPais",
            "type": "Element",
            "namespace": "http://www.portalfiscal.inf.br/nfe",
            "min_length": 2,
            "max_length": 60,
            "white_space": "preserve",
            "pattern": r"^(?:[!-ÿ]{1}[ -ÿ]{0,}[!-ÿ]{1}|[!-ÿ]{1})$",
        },
    )
    fone: str | None = field(
        default=None,
        metadata={
            "type": "Element",
            "namespace": "http://www.portalfiscal.inf.br/nfe",
            "white_space": "preserve",
            "pattern": r"^(?:[0-9]{6,14})$",
        },
    )


@dataclass(kw_only=True)
class TIpi:
    """
    Tipo: Dados do IPI.

    :ivar cnpjprod: CNPJ do produtor da mercadoria, quando diferente do
        emitente. Somente para os casos de exportação direta ou
        indireta.
    :ivar c_selo: Código do selo de controle do IPI
    :ivar q_selo: Quantidade de selo de controle do IPI
    :ivar c_enq: Código de Enquadramento Legal do IPI (tabela a ser
        criada pela RFB)
    :ivar ipitrib:
    :ivar ipint:
    """

    cnpjprod: str | None = field(
        default=None,
        metadata={
            "name": "CNPJProd",
            "type": "Element",
            "namespace": "http://www.portalfiscal.inf.br/nfe",
            "max_length": 14,
            "white_space": "preserve",
            "pattern": r"^(?:[0-9A-Z]{12}[0-9]{2})$",
        },
    )
    c_selo: str | None = field(
        default=None,
        metadata={
            "name": "cSelo",
            "type": "Element",
            "namespace": "http://www.portalfiscal.inf.br/nfe",
            "min_length": 1,
            "max_length": 60,
            "white_space": "preserve",
            "pattern": r"^(?:[!-ÿ]{1}[ -ÿ]{0,}[!-ÿ]{1}|[!-ÿ]{1})$",
        },
    )
    q_selo: str | None = field(
        default=None,
        metadata={
            "name": "qSelo",
            "type": "Element",
            "namespace": "http://www.portalfiscal.inf.br/nfe",
            "white_space": "preserve",
            "pattern": r"^(?:[0-9]{1,12})$",
        },
    )
    c_enq: str = field(
        metadata={
            "name": "cEnq",
            "type": "Element",
            "namespace": "http://www.portalfiscal.inf.br/nfe",
            "min_length": 1,
            "max_length": 3,
            "white_space": "preserve",
            "pattern": r"^(?:[!-ÿ]{1}[ -ÿ]{0,}[!-ÿ]{1}|[!-ÿ]{1})$",
        }
    )
    ipitrib: TIpi.IPITrib | None = field(
        default=None,
        metadata={
            "name": "IPITrib",
            "type": "Element",
            "namespace": "http://www.portalfiscal.inf.br/nfe",
        },
    )
    ipint: TIpi.IPINT | None = field(
        default=None,
        metadata={
            "name": "IPINT",
            "type": "Element",
            "namespace": "http://www.portalfiscal.inf.br/nfe",
        },
    )

    @dataclass(kw_only=True)
    class IPITrib:
        """
        :ivar cst: Código da Situação Tributária do IPI: 00-Entrada com
            recuperação de crédito 49 - Outras entradas 50-Saída
            tributada 99-Outras saídas
        :ivar v_bc: Valor da BC do IPI
        :ivar p_ipi: Alíquota do IPI
        :ivar q_unid: Quantidade total na unidade padrão para tributação
        :ivar v_unid: Valor por Unidade Tributável. Informar o valor do
            imposto Pauta por unidade de medida.
        :ivar v_ipi: Valor do IPI
        """

        cst: IPITribCST = field(
            metadata={
                "name": "CST",
                "type": "Element",
                "namespace": "http://www.portalfiscal.inf.br/nfe",
                "white_space": "preserve",
            }
        )
        v_bc: str | None = field(
            default=None,
            metadata={
                "name": "vBC",
                "type": "Element",
                "namespace": "http://www.portalfiscal.inf.br/nfe",
                "white_space": "preserve",
                "pattern": r"^(?:0|0\.[0-9]{2}|[1-9]{1}[0-9]{0,12}(\.[0-9]{2})?)$",
            },
        )
        p_ipi: str | None = field(
            default=None,
            metadata={
                "name": "pIPI",
                "type": "Element",
                "namespace": "http://www.portalfiscal.inf.br/nfe",
                "white_space": "preserve",
                "pattern": r"^(?:0|0\.[0-9]{2,4}|[1-9]{1}[0-9]{0,2}(\.[0-9]{2,4})?)$",
            },
        )
        q_unid: str | None = field(
            default=None,
            metadata={
                "name": "qUnid",
                "type": "Element",
                "namespace": "http://www.portalfiscal.inf.br/nfe",
                "white_space": "preserve",
                "pattern": r"^(?:0|0\.[0-9]{1,4}|[1-9]{1}[0-9]{0,11}|[1-9]{1}[0-9]{0,11}(\.[0-9]{1,4})?)$",
            },
        )
        v_unid: str | None = field(
            default=None,
            metadata={
                "name": "vUnid",
                "type": "Element",
                "namespace": "http://www.portalfiscal.inf.br/nfe",
                "white_space": "preserve",
                "pattern": r"^(?:0|0\.[0-9]{4}|[1-9]{1}[0-9]{0,10}(\.[0-9]{4})?)$",
            },
        )
        v_ipi: str = field(
            metadata={
                "name": "vIPI",
                "type": "Element",
                "namespace": "http://www.portalfiscal.inf.br/nfe",
                "white_space": "preserve",
                "pattern": r"^(?:0|0\.[0-9]{2}|[1-9]{1}[0-9]{0,12}(\.[0-9]{2})?)$",
            }
        )

    @dataclass(kw_only=True)
    class IPINT:
        """
        :ivar cst: Código da Situação Tributária do IPI: 01-Entrada
            tributada com alíquota zero 02-Entrada isenta 03-Entrada
            não-tributada 04-Entrada imune 05-Entrada com suspensão
            51-Saída tributada com alíquota zero 52-Saída isenta
            53-Saída não-tributada 54-Saída imune 55-Saída com suspensão
        """

        cst: IPINTCST = field(
            metadata={
                "name": "CST",
                "type": "Element",
                "namespace": "http://www.portalfiscal.inf.br/nfe",
                "white_space": "preserve",
            }
        )


@dataclass(kw_only=True)
class TLocal:
    """
    Tipo Dados do Local de Retirada ou Entrega // 24/10/08 - tamanho mínimo
    // v2.0.

    :ivar cnpj: CNPJ
    :ivar cpf: CPF (v2.0)
    :ivar x_nome: Razão Social ou Nome do Expedidor/Recebedor
    :ivar x_lgr: Logradouro
    :ivar nro: Número
    :ivar x_cpl: Complemento
    :ivar x_bairro: Bairro
    :ivar c_mun: Código do município (utilizar a tabela do IBGE)
    :ivar x_mun: Nome do município
    :ivar uf: Sigla da UF
    :ivar cep: CEP
    :ivar c_pais: Código de Pais
    :ivar x_pais: Nome do país
    :ivar fone: Telefone, preencher com Código DDD + número do telefone
        , nas operações com exterior é permtido informar o código do
        país + código da localidade + número do telefone
    :ivar email: Informar o e-mail do expedidor/Recebedor. O campo pode
        ser utilizado para informar o e-mail de recepção da NF-e
        indicada pelo expedidor
    :ivar ie: Inscrição Estadual (v2.0)
    """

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
    x_nome: str | None = field(
        default=None,
        metadata={
            "name": "xNome",
            "type": "Element",
            "namespace": "http://www.portalfiscal.inf.br/nfe",
            "min_length": 2,
            "max_length": 60,
            "white_space": "preserve",
            "pattern": r"^(?:[!-ÿ]{1}[ -ÿ]{0,}[!-ÿ]{1}|[!-ÿ]{1})$",
        },
    )
    x_lgr: str = field(
        metadata={
            "name": "xLgr",
            "type": "Element",
            "namespace": "http://www.portalfiscal.inf.br/nfe",
            "min_length": 2,
            "max_length": 60,
            "white_space": "preserve",
            "pattern": r"^(?:[!-ÿ]{1}[ -ÿ]{0,}[!-ÿ]{1}|[!-ÿ]{1})$",
        }
    )
    nro: str = field(
        metadata={
            "type": "Element",
            "namespace": "http://www.portalfiscal.inf.br/nfe",
            "min_length": 1,
            "max_length": 60,
            "white_space": "preserve",
            "pattern": r"^(?:[!-ÿ]{1}[ -ÿ]{0,}[!-ÿ]{1}|[!-ÿ]{1})$",
        }
    )
    x_cpl: str | None = field(
        default=None,
        metadata={
            "name": "xCpl",
            "type": "Element",
            "namespace": "http://www.portalfiscal.inf.br/nfe",
            "min_length": 1,
            "max_length": 60,
            "white_space": "preserve",
            "pattern": r"^(?:[!-ÿ]{1}[ -ÿ]{0,}[!-ÿ]{1}|[!-ÿ]{1})$",
        },
    )
    x_bairro: str = field(
        metadata={
            "name": "xBairro",
            "type": "Element",
            "namespace": "http://www.portalfiscal.inf.br/nfe",
            "min_length": 2,
            "max_length": 60,
            "white_space": "preserve",
            "pattern": r"^(?:[!-ÿ]{1}[ -ÿ]{0,}[!-ÿ]{1}|[!-ÿ]{1})$",
        }
    )
    c_mun: str = field(
        metadata={
            "name": "cMun",
            "type": "Element",
            "namespace": "http://www.portalfiscal.inf.br/nfe",
            "white_space": "preserve",
            "pattern": r"^(?:[0-9]{7})$",
        }
    )
    x_mun: str = field(
        metadata={
            "name": "xMun",
            "type": "Element",
            "namespace": "http://www.portalfiscal.inf.br/nfe",
            "min_length": 2,
            "max_length": 60,
            "white_space": "preserve",
            "pattern": r"^(?:[!-ÿ]{1}[ -ÿ]{0,}[!-ÿ]{1}|[!-ÿ]{1})$",
        }
    )
    uf: TUf = field(
        metadata={
            "name": "UF",
            "type": "Element",
            "namespace": "http://www.portalfiscal.inf.br/nfe",
        }
    )
    cep: str | None = field(
        default=None,
        metadata={
            "name": "CEP",
            "type": "Element",
            "namespace": "http://www.portalfiscal.inf.br/nfe",
            "white_space": "preserve",
            "pattern": r"^(?:[0-9]{8})$",
        },
    )
    c_pais: str | None = field(
        default=None,
        metadata={
            "name": "cPais",
            "type": "Element",
            "namespace": "http://www.portalfiscal.inf.br/nfe",
            "white_space": "preserve",
            "pattern": r"^(?:[0-9]{1,4})$",
        },
    )
    x_pais: str | None = field(
        default=None,
        metadata={
            "name": "xPais",
            "type": "Element",
            "namespace": "http://www.portalfiscal.inf.br/nfe",
            "min_length": 2,
            "max_length": 60,
            "white_space": "preserve",
            "pattern": r"^(?:[!-ÿ]{1}[ -ÿ]{0,}[!-ÿ]{1}|[!-ÿ]{1})$",
        },
    )
    fone: str | None = field(
        default=None,
        metadata={
            "type": "Element",
            "namespace": "http://www.portalfiscal.inf.br/nfe",
            "white_space": "preserve",
            "pattern": r"^(?:[0-9]{6,14})$",
        },
    )
    email: str | None = field(
        default=None,
        metadata={
            "type": "Element",
            "namespace": "http://www.portalfiscal.inf.br/nfe",
            "min_length": 1,
            "max_length": 60,
            "white_space": "preserve",
            "pattern": r"^(?:[!-ÿ]{1}[ -ÿ]{0,}[!-ÿ]{1}|[!-ÿ]{1})$",
        },
    )
    ie: str | None = field(
        default=None,
        metadata={
            "name": "IE",
            "type": "Element",
            "namespace": "http://www.portalfiscal.inf.br/nfe",
            "max_length": 14,
            "white_space": "preserve",
            "pattern": r"^(?:[0-9]{2,14}|ISENTO)$",
        },
    )


@dataclass(kw_only=True)
class TRetConsReciNFe:
    """
    Tipo Retorno do Pedido de Consulta do Recido do Lote de Notas Fiscais
    Eletrônicas.

    :ivar tp_amb: Identificação do Ambiente: 1 - Produção 2 -
        Homologação
    :ivar ver_aplic: Versão do Aplicativo que processou a NF-e
    :ivar n_rec: Número do Recibo Consultado
    :ivar c_stat: Código do status da mensagem enviada.
    :ivar x_motivo: Descrição literal do status do serviço solicitado.
    :ivar c_uf: código da UF de atendimento
    :ivar dh_recbto: Data e hora de processamento, no formato AAAA-MM-
        DDTHH:MM:SSTZD. Em caso de Rejeição, com data e hora do
        recebimento do Lote de NF-e enviado.
    :ivar c_msg: Código da Mensagem (v2.0) alterado para tamanho
        variavel 1-4. (NT2011/004)
    :ivar x_msg: Mensagem da SEFAZ para o emissor. (v2.0)
    :ivar prot_nfe: Protocolo de status resultado do processamento da
        NF-e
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
    n_rec: str = field(
        metadata={
            "name": "nRec",
            "type": "Element",
            "namespace": "http://www.portalfiscal.inf.br/nfe",
            "max_length": 15,
            "white_space": "preserve",
            "pattern": r"^(?:[0-9]{15})$",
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
    c_msg: str | None = field(
        default=None,
        metadata={
            "name": "cMsg",
            "type": "Element",
            "namespace": "http://www.portalfiscal.inf.br/nfe",
            "white_space": "preserve",
            "pattern": r"^(?:[0-9]{1,4})$",
        },
    )
    x_msg: str | None = field(
        default=None,
        metadata={
            "name": "xMsg",
            "type": "Element",
            "namespace": "http://www.portalfiscal.inf.br/nfe",
            "min_length": 1,
            "max_length": 200,
            "white_space": "preserve",
            "pattern": r"^(?:[!-ÿ]{1}[ -ÿ]{0,}[!-ÿ]{1}|[!-ÿ]{1})$",
        },
    )
    prot_nfe: list[TProtNFe] = field(
        default_factory=list,
        metadata={
            "name": "protNFe",
            "type": "Element",
            "namespace": "http://www.portalfiscal.inf.br/nfe",
            "max_occurs": 50,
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
class TRetEnviNFe:
    """
    Tipo Retorno do Pedido de Autorização da Nota Fiscal Eletrônica.

    :ivar tp_amb: Identificação do Ambiente: 1 - Produção 2 -
        Homologação
    :ivar ver_aplic: Versão do Aplicativo que recebeu o Lote.
    :ivar c_stat: Código do status da mensagem enviada.
    :ivar x_motivo: Descrição literal do status do serviço solicitado.
    :ivar c_uf: código da UF de atendimento
    :ivar dh_recbto: Data e hora do recebimento, no formato AAAA-MM-
        DDTHH:MM:SSTZD
    :ivar inf_rec: Dados do Recibo do Lote
    :ivar prot_nfe: Protocolo de status resultado do processamento
        sincrono da NFC-e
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
    inf_rec: TRetEnviNFe.InfRec | None = field(
        default=None,
        metadata={
            "name": "infRec",
            "type": "Element",
            "namespace": "http://www.portalfiscal.inf.br/nfe",
        },
    )
    prot_nfe: TProtNFe | None = field(
        default=None,
        metadata={
            "name": "protNFe",
            "type": "Element",
            "namespace": "http://www.portalfiscal.inf.br/nfe",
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
    class InfRec:
        """
        :ivar n_rec: Número do Recibo
        :ivar t_med: Tempo médio de resposta do serviço (em segundos)
            dos últimos 5 minutos
        """

        n_rec: str = field(
            metadata={
                "name": "nRec",
                "type": "Element",
                "namespace": "http://www.portalfiscal.inf.br/nfe",
                "max_length": 15,
                "white_space": "preserve",
                "pattern": r"^(?:[0-9]{15})$",
            }
        )
        t_med: str = field(
            metadata={
                "name": "tMed",
                "type": "Element",
                "namespace": "http://www.portalfiscal.inf.br/nfe",
                "white_space": "preserve",
                "pattern": r"^(?:[0-9]{1,4})$",
            }
        )


@dataclass(kw_only=True)
class TVeiculo:
    """
    Tipo Dados do Veículo.

    :ivar placa: Placa do veículo (NT2011/004)
    :ivar uf: Sigla da UF
    :ivar rntc: Registro Nacional de Transportador de Carga (ANTT)
    """

    placa: str = field(
        metadata={
            "type": "Element",
            "namespace": "http://www.portalfiscal.inf.br/nfe",
            "white_space": "preserve",
            "pattern": r"^(?:[A-Z]{2,3}[0-9]{4}|[A-Z]{3,4}[0-9]{3}|[A-Z0-9]{7})$",
        }
    )
    uf: TUf | None = field(
        default=None,
        metadata={
            "name": "UF",
            "type": "Element",
            "namespace": "http://www.portalfiscal.inf.br/nfe",
        },
    )
    rntc: str | None = field(
        default=None,
        metadata={
            "name": "RNTC",
            "type": "Element",
            "namespace": "http://www.portalfiscal.inf.br/nfe",
            "min_length": 1,
            "max_length": 20,
            "white_space": "preserve",
            "pattern": r"^(?:[!-ÿ]{1}[ -ÿ]{0,}[!-ÿ]{1}|[!-ÿ]{1})$",
        },
    )


@dataclass(kw_only=True)
class TNFe:
    """
    Tipo Nota Fiscal Eletrônica.

    :ivar inf_nfe: Informações da Nota Fiscal eletrônica
    :ivar inf_nfe_supl: Informações suplementares Nota Fiscal
    :ivar signature:
    """

    inf_nfe: TNFe.InfNFe = field(
        metadata={
            "name": "infNFe",
            "type": "Element",
            "namespace": "http://www.portalfiscal.inf.br/nfe",
        }
    )
    inf_nfe_supl: TNFe.InfNFeSupl | None = field(
        default=None,
        metadata={
            "name": "infNFeSupl",
            "type": "Element",
            "namespace": "http://www.portalfiscal.inf.br/nfe",
        },
    )
    signature: Signature = field(
        metadata={
            "name": "Signature",
            "type": "Element",
            "namespace": "http://www.w3.org/2000/09/xmldsig#",
        }
    )

    @dataclass(kw_only=True)
    class InfNFe:
        """
        :ivar ide: identificação da NF-e
        :ivar emit: Identificação do emitente
        :ivar avulsa: Emissão de avulsa, informar os dados do Fisco
            emitente
        :ivar dest: Identificação do Destinatário
        :ivar retirada: Identificação do Local de Retirada (informar
            apenas quando for diferente do endereço do remetente)
        :ivar entrega: Identificação do Local de Entrega (informar
            apenas quando for diferente do endereço do destinatário)
        :ivar aut_xml: Pessoas autorizadas para o download do XML da
            NF-e
        :ivar det: Dados dos detalhes da NF-e
        :ivar total: Dados dos totais da NF-e
        :ivar transp: Dados dos transportes da NF-e
        :ivar cobr: Dados da cobrança da NF-e
        :ivar pag: Dados de Pagamento. Obrigatório apenas para (NFC-e)
            NT 2012/004
        :ivar inf_intermed: Grupo de Informações do Intermediador da
            Transação
        :ivar g_pgto_vinc: Informações da Vinculação com a Transação de
            Pagamento
        :ivar inf_adic: Informações adicionais da NF-e
        :ivar exporta: Informações de exportação
        :ivar compra: Informações de compras  (Nota de Empenho, Pedido e
            Contrato)
        :ivar cana: Informações de registro aquisições de cana
        :ivar inf_resp_tec: Informações do Responsável Técnico pela
            emissão do DF-e
        :ivar inf_solic_nff: Grupo para informações da solicitação da
            NFF
        :ivar agropecuario: Produtos Agropecurários Animais, Vegetais e
            Florestais
        :ivar inf_paa: Grupo de Informação do Provedor de Assinatura e
            Autorização
        :ivar versao: Versão do leiaute (v4.00)
        :ivar id: PL_005d - 11/08/09 - validação do Id
        """

        ide: TNFe.InfNFe.Ide = field(
            metadata={
                "type": "Element",
                "namespace": "http://www.portalfiscal.inf.br/nfe",
            }
        )
        emit: TNFe.InfNFe.Emit = field(
            metadata={
                "type": "Element",
                "namespace": "http://www.portalfiscal.inf.br/nfe",
            }
        )
        avulsa: TNFe.InfNFe.Avulsa | None = field(
            default=None,
            metadata={
                "type": "Element",
                "namespace": "http://www.portalfiscal.inf.br/nfe",
            },
        )
        dest: TNFe.InfNFe.Dest | None = field(
            default=None,
            metadata={
                "type": "Element",
                "namespace": "http://www.portalfiscal.inf.br/nfe",
            },
        )
        retirada: TLocal | None = field(
            default=None,
            metadata={
                "type": "Element",
                "namespace": "http://www.portalfiscal.inf.br/nfe",
            },
        )
        entrega: TLocal | None = field(
            default=None,
            metadata={
                "type": "Element",
                "namespace": "http://www.portalfiscal.inf.br/nfe",
            },
        )
        aut_xml: list[TNFe.InfNFe.AutXML] = field(
            default_factory=list,
            metadata={
                "name": "autXML",
                "type": "Element",
                "namespace": "http://www.portalfiscal.inf.br/nfe",
                "max_occurs": 10,
            },
        )
        det: list[TNFe.InfNFe.Det] = field(
            default_factory=list,
            metadata={
                "type": "Element",
                "namespace": "http://www.portalfiscal.inf.br/nfe",
                "min_occurs": 1,
                "max_occurs": 990,
            },
        )
        total: TNFe.InfNFe.Total = field(
            metadata={
                "type": "Element",
                "namespace": "http://www.portalfiscal.inf.br/nfe",
            }
        )
        transp: TNFe.InfNFe.Transp = field(
            metadata={
                "type": "Element",
                "namespace": "http://www.portalfiscal.inf.br/nfe",
            }
        )
        cobr: TNFe.InfNFe.Cobr | None = field(
            default=None,
            metadata={
                "type": "Element",
                "namespace": "http://www.portalfiscal.inf.br/nfe",
            },
        )
        pag: TNFe.InfNFe.Pag = field(
            metadata={
                "type": "Element",
                "namespace": "http://www.portalfiscal.inf.br/nfe",
            }
        )
        inf_intermed: TNFe.InfNFe.InfIntermed | None = field(
            default=None,
            metadata={
                "name": "infIntermed",
                "type": "Element",
                "namespace": "http://www.portalfiscal.inf.br/nfe",
            },
        )
        g_pgto_vinc: TPgtoVinc | None = field(
            default=None,
            metadata={
                "name": "gPgtoVinc",
                "type": "Element",
                "namespace": "http://www.portalfiscal.inf.br/nfe",
            },
        )
        inf_adic: TNFe.InfNFe.InfAdic | None = field(
            default=None,
            metadata={
                "name": "infAdic",
                "type": "Element",
                "namespace": "http://www.portalfiscal.inf.br/nfe",
            },
        )
        exporta: TNFe.InfNFe.Exporta | None = field(
            default=None,
            metadata={
                "type": "Element",
                "namespace": "http://www.portalfiscal.inf.br/nfe",
            },
        )
        compra: TNFe.InfNFe.Compra | None = field(
            default=None,
            metadata={
                "type": "Element",
                "namespace": "http://www.portalfiscal.inf.br/nfe",
            },
        )
        cana: TNFe.InfNFe.Cana | None = field(
            default=None,
            metadata={
                "type": "Element",
                "namespace": "http://www.portalfiscal.inf.br/nfe",
            },
        )
        inf_resp_tec: TInfRespTec | None = field(
            default=None,
            metadata={
                "name": "infRespTec",
                "type": "Element",
                "namespace": "http://www.portalfiscal.inf.br/nfe",
            },
        )
        inf_solic_nff: TNFe.InfNFe.InfSolicNFF | None = field(
            default=None,
            metadata={
                "name": "infSolicNFF",
                "type": "Element",
                "namespace": "http://www.portalfiscal.inf.br/nfe",
            },
        )
        agropecuario: TNFe.InfNFe.Agropecuario | None = field(
            default=None,
            metadata={
                "type": "Element",
                "namespace": "http://www.portalfiscal.inf.br/nfe",
            },
        )
        inf_paa: TNFe.InfNFe.InfPAA | None = field(
            default=None,
            metadata={
                "name": "infPAA",
                "type": "Element",
                "namespace": "http://www.portalfiscal.inf.br/nfe",
            },
        )
        versao: str = field(
            metadata={
                "type": "Attribute",
                "white_space": "preserve",
                "pattern": r"^(?:[1-9]{1}\.[0-9]{2})$",
            }
        )
        id: str = field(
            metadata={
                "name": "Id",
                "type": "Attribute",
                "pattern": r"^(?:NFe[0-9]{6}[0-9A-Z]{12}[0-9]{26})$",
                "id": True,
            }
        )

        @dataclass(kw_only=True)
        class Ide:
            """
            :ivar c_uf: Código da UF do emitente do Documento Fiscal.
                Utilizar a Tabela do IBGE.
            :ivar c_nf: Código numérico que compõe a Chave de Acesso.
                Número aleatório gerado pelo emitente para cada NF-e.
            :ivar nat_op: Descrição da Natureza da Operação
            :ivar mod: Código do modelo do Documento Fiscal. 55 = NF-e;
                65 = NFC-e.
            :ivar serie: Série do Documento Fiscal
            :ivar n_nf: Número do Documento Fiscal
            :ivar dh_emi: Data e Hora de emissão do Documento Fiscal
                (AAAA-MM-DDThh:mm:ssTZD) ex.: 2012-09-01T13:00:00-03:00
            :ivar dh_sai_ent: Data e Hora da saída ou de entrada da
                mercadoria / produto (AAAA-MM-DDTHH:mm:ssTZD)
            :ivar d_prev_entrega: Data da previsão de entrega ou
                disponibilização do bem (AAAA-MM-DD)
            :ivar tp_nf: Tipo do Documento Fiscal (0 - entrada; 1 -
                saída)
            :ivar id_dest: Identificador de Local de destino da operação
                (1-Interna;2-Interestadual;3-Exterior)
            :ivar c_mun_fg: Código do Município de Ocorrência do Fato
                Gerador (utilizar a tabela do IBGE)
            :ivar c_mun_fgibs: Informar o município de ocorrência do
                fato gerador do fato gerador do IBS / CBS. Campo
                preenchido somente quando "indPres = 5 (Operação
                presencial, fora do estabelecimento)", e não estiver
                preenchido o endereço do destinatário (grupo: E05) nem o
                local de entrega (grupo: G01).
            :ivar tp_imp: Formato de impressão do DANFE: 0 - Sem DANFE;
                1 - DANFE Retrato; 2 - DANFE Paisagem; 3 - DANFE
                Simplificado; 4 - DANFE NFC-e; 5 - DANFE NFC-e em
                mensagem eletrônica; 6 - DANFE Simplificado Tipo 2 (nas
                condições do Ajuste SINIEF 13/26).
            :ivar tp_emis: Forma de emissão da NF-e: 1 - Normal; 2 -
                Contingência FS; 3 - Regime Especial NFF (NT 2021.002);
                4 - Contingência DPEC; 5 - Contingência FSDA; 6 -
                Contingência SVC - AN; 7 - Contingência SVC - RS; 9 -
                Contingência off-line da NFC-e e da NF-e com DANFE
                Simplificado Tipo 2.
            :ivar c_dv: Digito Verificador da Chave de Acesso da NF-e
            :ivar tp_amb: Identificação do Ambiente: 1 - Produção 2 -
                Homologação
            :ivar fin_nfe: Finalidade da emissão da NF-e: 1 - NFe normal
                2 - NFe complementar 3 - NFe de ajuste 4 -
                Devolução/Retorno 5 - Nota de crédito 6 - Nota de débito
            :ivar tp_nfdebito: Tipo de Nota de Débito
            :ivar tp_nfcredito: Tipo de Nota de Crédito
            :ivar ind_final: Indica operação com consumidor final
                (0-Não;1-Consumidor Final)
            :ivar ind_pres: Indicador de presença do comprador no
                estabelecimento comercial no momento da oepração: 0 -
                Não se aplica (ex.: Nota Fiscal complementar ou de
                ajuste); 1 - Operação presencial; 2 - Operação não
                presencial, internet; 3 - Operação não presencial,
                teleatendimento; 4 - Operação não presencial com NFC-e e
                NFe com DANFE Simplificado Tipo 2 (com entrega); 5 -
                Operação presencial, fora do estabelecimento; 9 -
                Operação não presencial, outros.
            :ivar ind_intermed: Indicador de intermediador/marketplace
                0=Operação sem intermediador (em site ou plataforma
                própria) 1=Operação em site ou plataforma de terceiros
                (intermediadores/marketplace)
            :ivar c_ind_op: Código indicador do local da operação de
                fornecimento
            :ivar proc_emi: Processo de emissão utilizado com a seguinte
                codificação: 0 - emissão de NF-e com aplicativo do
                contribuinte; 1 - emissão de NF-e avulsa pelo Fisco; 2 -
                emissão de NF-e avulsa, pelo contribuinte com seu
                certificado digital, através do site do Fisco; 3 -
                emissão de NF-e pelo contribuinte com aplicativo
                fornecido pelo Fisco; 4 - emissão de NF-e por Provedor
                de Assinatura e Autorização - PAA.
            :ivar ver_proc: versão do aplicativo utilizado no processo
                de emissão
            :ivar dh_cont: Informar a data e hora de entrada em
                contingência contingência no formato  (AAAA-MM-
                DDThh:mm:ssTZD) ex.: 2012-09-01T13:00:00-03:00.
            :ivar x_just: Informar a Justificativa da entrada
            :ivar nfref: Grupo de infromações da NF referenciada
            :ivar g_compra_gov: Grupo de Compras Governamentais
            :ivar g_pag_antecipado: Informado para abater as parcelas de
                antecipação de pagamento, conforme Art. 10. § 4º
            """

            c_uf: TCodUfIBGE = field(
                metadata={
                    "name": "cUF",
                    "type": "Element",
                    "namespace": "http://www.portalfiscal.inf.br/nfe",
                }
            )
            c_nf: str = field(
                metadata={
                    "name": "cNF",
                    "type": "Element",
                    "namespace": "http://www.portalfiscal.inf.br/nfe",
                    "white_space": "preserve",
                    "pattern": r"^(?:[0-9]{8})$",
                }
            )
            nat_op: str = field(
                metadata={
                    "name": "natOp",
                    "type": "Element",
                    "namespace": "http://www.portalfiscal.inf.br/nfe",
                    "min_length": 1,
                    "max_length": 60,
                    "white_space": "preserve",
                    "pattern": r"^(?:[!-ÿ]{1}[ -ÿ]{0,}[!-ÿ]{1}|[!-ÿ]{1})$",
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
            n_nf: str = field(
                metadata={
                    "name": "nNF",
                    "type": "Element",
                    "namespace": "http://www.portalfiscal.inf.br/nfe",
                    "white_space": "preserve",
                    "pattern": r"^(?:[1-9]{1}[0-9]{0,8})$",
                }
            )
            dh_emi: str = field(
                metadata={
                    "name": "dhEmi",
                    "type": "Element",
                    "namespace": "http://www.portalfiscal.inf.br/nfe",
                    "white_space": "preserve",
                    "pattern": r"^(?:(((20(([02468][048])|([13579][26]))-02-29))|(20[0-9][0-9])-((((0[1-9])|(1[0-2]))-((0[1-9])|(1\d)|(2[0-8])))|((((0[13578])|(1[02]))-31)|(((0[1,3-9])|(1[0-2]))-(29|30)))))T(20|21|22|23|[0-1]\d):[0-5]\d:[0-5]\d([\-,\+](0[0-9]|10|11):00|([\+](12):00)))$",
                }
            )
            dh_sai_ent: str | None = field(
                default=None,
                metadata={
                    "name": "dhSaiEnt",
                    "type": "Element",
                    "namespace": "http://www.portalfiscal.inf.br/nfe",
                    "white_space": "preserve",
                    "pattern": r"^(?:(((20(([02468][048])|([13579][26]))-02-29))|(20[0-9][0-9])-((((0[1-9])|(1[0-2]))-((0[1-9])|(1\d)|(2[0-8])))|((((0[13578])|(1[02]))-31)|(((0[1,3-9])|(1[0-2]))-(29|30)))))T(20|21|22|23|[0-1]\d):[0-5]\d:[0-5]\d([\-,\+](0[0-9]|10|11):00|([\+](12):00)))$",
                },
            )
            d_prev_entrega: str | None = field(
                default=None,
                metadata={
                    "name": "dPrevEntrega",
                    "type": "Element",
                    "namespace": "http://www.portalfiscal.inf.br/nfe",
                    "white_space": "preserve",
                    "pattern": r"^(?:(((20(([02468][048])|([13579][26]))-02-29))|(20[0-9][0-9])-((((0[1-9])|(1[0-2]))-((0[1-9])|(1\d)|(2[0-8])))|((((0[13578])|(1[02]))-31)|(((0[1,3-9])|(1[0-2]))-(29|30))))))$",
                },
            )
            tp_nf: IdetpNF = field(
                metadata={
                    "name": "tpNF",
                    "type": "Element",
                    "namespace": "http://www.portalfiscal.inf.br/nfe",
                    "white_space": "preserve",
                }
            )
            id_dest: IdeidDest = field(
                metadata={
                    "name": "idDest",
                    "type": "Element",
                    "namespace": "http://www.portalfiscal.inf.br/nfe",
                    "white_space": "preserve",
                }
            )
            c_mun_fg: str = field(
                metadata={
                    "name": "cMunFG",
                    "type": "Element",
                    "namespace": "http://www.portalfiscal.inf.br/nfe",
                    "white_space": "preserve",
                    "pattern": r"^(?:[0-9]{7})$",
                }
            )
            c_mun_fgibs: str | None = field(
                default=None,
                metadata={
                    "name": "cMunFGIBS",
                    "type": "Element",
                    "namespace": "http://www.portalfiscal.inf.br/nfe",
                    "white_space": "preserve",
                    "pattern": r"^(?:[0-9]{7})$",
                },
            )
            tp_imp: IdetpImp = field(
                metadata={
                    "name": "tpImp",
                    "type": "Element",
                    "namespace": "http://www.portalfiscal.inf.br/nfe",
                    "white_space": "preserve",
                }
            )
            tp_emis: IdetpEmis = field(
                metadata={
                    "name": "tpEmis",
                    "type": "Element",
                    "namespace": "http://www.portalfiscal.inf.br/nfe",
                    "white_space": "preserve",
                }
            )
            c_dv: str = field(
                metadata={
                    "name": "cDV",
                    "type": "Element",
                    "namespace": "http://www.portalfiscal.inf.br/nfe",
                    "white_space": "preserve",
                    "pattern": r"^(?:[0-9]{1})$",
                }
            )
            tp_amb: TAmb = field(
                metadata={
                    "name": "tpAmb",
                    "type": "Element",
                    "namespace": "http://www.portalfiscal.inf.br/nfe",
                }
            )
            fin_nfe: TFinNFe = field(
                metadata={
                    "name": "finNFe",
                    "type": "Element",
                    "namespace": "http://www.portalfiscal.inf.br/nfe",
                }
            )
            tp_nfdebito: TTpNFDebito | None = field(
                default=None,
                metadata={
                    "name": "tpNFDebito",
                    "type": "Element",
                    "namespace": "http://www.portalfiscal.inf.br/nfe",
                },
            )
            tp_nfcredito: TTpNFCredito | None = field(
                default=None,
                metadata={
                    "name": "tpNFCredito",
                    "type": "Element",
                    "namespace": "http://www.portalfiscal.inf.br/nfe",
                },
            )
            ind_final: IdeindFinal = field(
                metadata={
                    "name": "indFinal",
                    "type": "Element",
                    "namespace": "http://www.portalfiscal.inf.br/nfe",
                    "white_space": "preserve",
                }
            )
            ind_pres: IdeindPres = field(
                metadata={
                    "name": "indPres",
                    "type": "Element",
                    "namespace": "http://www.portalfiscal.inf.br/nfe",
                    "white_space": "preserve",
                }
            )
            ind_intermed: IdeindIntermed | None = field(
                default=None,
                metadata={
                    "name": "indIntermed",
                    "type": "Element",
                    "namespace": "http://www.portalfiscal.inf.br/nfe",
                    "white_space": "preserve",
                },
            )
            c_ind_op: str | None = field(
                default=None,
                metadata={
                    "name": "cIndOp",
                    "type": "Element",
                    "namespace": "http://www.portalfiscal.inf.br/nfe",
                    "white_space": "preserve",
                    "pattern": r"^(?:[0-9]{6})$",
                },
            )
            proc_emi: TProcEmi = field(
                metadata={
                    "name": "procEmi",
                    "type": "Element",
                    "namespace": "http://www.portalfiscal.inf.br/nfe",
                }
            )
            ver_proc: str = field(
                metadata={
                    "name": "verProc",
                    "type": "Element",
                    "namespace": "http://www.portalfiscal.inf.br/nfe",
                    "min_length": 1,
                    "max_length": 20,
                    "white_space": "preserve",
                    "pattern": r"^(?:[!-ÿ]{1}[ -ÿ]{0,}[!-ÿ]{1}|[!-ÿ]{1})$",
                }
            )
            dh_cont: str | None = field(
                default=None,
                metadata={
                    "name": "dhCont",
                    "type": "Element",
                    "namespace": "http://www.portalfiscal.inf.br/nfe",
                    "white_space": "preserve",
                    "pattern": r"^(?:(((20(([02468][048])|([13579][26]))-02-29))|(20[0-9][0-9])-((((0[1-9])|(1[0-2]))-((0[1-9])|(1\d)|(2[0-8])))|((((0[13578])|(1[02]))-31)|(((0[1,3-9])|(1[0-2]))-(29|30)))))T(20|21|22|23|[0-1]\d):[0-5]\d:[0-5]\d([\-,\+](0[0-9]|10|11):00|([\+](12):00)))$",
                },
            )
            x_just: str | None = field(
                default=None,
                metadata={
                    "name": "xJust",
                    "type": "Element",
                    "namespace": "http://www.portalfiscal.inf.br/nfe",
                    "min_length": 15,
                    "max_length": 256,
                    "white_space": "preserve",
                    "pattern": r"^(?:[!-ÿ]{1}[ -ÿ]{0,}[!-ÿ]{1}|[!-ÿ]{1})$",
                },
            )
            nfref: list[TNFe.InfNFe.Ide.NFref] = field(
                default_factory=list,
                metadata={
                    "name": "NFref",
                    "type": "Element",
                    "namespace": "http://www.portalfiscal.inf.br/nfe",
                    "max_occurs": 999,
                },
            )
            g_compra_gov: TCompraGov | None = field(
                default=None,
                metadata={
                    "name": "gCompraGov",
                    "type": "Element",
                    "namespace": "http://www.portalfiscal.inf.br/nfe",
                },
            )
            g_pag_antecipado: TNFe.InfNFe.Ide.GPagAntecipado | None = field(
                default=None,
                metadata={
                    "name": "gPagAntecipado",
                    "type": "Element",
                    "namespace": "http://www.portalfiscal.inf.br/nfe",
                },
            )

            @dataclass(kw_only=True)
            class NFref:
                """
                :ivar ref_nfe: Chave de acesso das NF-e referenciadas.
                    Chave de acesso compostas por Código da UF (tabela
                    do IBGE) + AAMM da emissão + CNPJ do Emitente +
                    modelo, série e número da NF-e Referenciada + Código
                    Numérico + DV.
                :ivar ref_nfe_sig: Referencia uma NF-e (modelo 55)
                    emitida anteriormente pela sua Chave de Acesso com
                    código numérico zerado, permitindo manter o sigilo
                    da NF-e referenciada.
                :ivar ref_nf: Dados da NF modelo 1/1A referenciada ou NF
                    modelo 2 referenciada
                :ivar ref_nfp: Grupo com as informações NF de produtor
                    referenciada
                :ivar ref_cte: Utilizar esta TAG para referenciar um
                    CT-e emitido anteriormente, vinculada a NF-e atual
                :ivar ref_ecf: Grupo do Cupom Fiscal vinculado à NF-e
                """

                ref_nfe: str | None = field(
                    default=None,
                    metadata={
                        "name": "refNFe",
                        "type": "Element",
                        "namespace": "http://www.portalfiscal.inf.br/nfe",
                        "max_length": 44,
                        "white_space": "preserve",
                        "pattern": r"^(?:[0-9]{6}[0-9A-Z]{12}[0-9]{26})$",
                    },
                )
                ref_nfe_sig: str | None = field(
                    default=None,
                    metadata={
                        "name": "refNFeSig",
                        "type": "Element",
                        "namespace": "http://www.portalfiscal.inf.br/nfe",
                        "max_length": 44,
                        "white_space": "preserve",
                        "pattern": r"^(?:[0-9]{6}[0-9A-Z]{12}[0-9]{26})$",
                    },
                )
                ref_nf: TNFe.InfNFe.Ide.NFref.RefNF | None = field(
                    default=None,
                    metadata={
                        "name": "refNF",
                        "type": "Element",
                        "namespace": "http://www.portalfiscal.inf.br/nfe",
                    },
                )
                ref_nfp: TNFe.InfNFe.Ide.NFref.RefNFP | None = field(
                    default=None,
                    metadata={
                        "name": "refNFP",
                        "type": "Element",
                        "namespace": "http://www.portalfiscal.inf.br/nfe",
                    },
                )
                ref_cte: str | None = field(
                    default=None,
                    metadata={
                        "name": "refCTe",
                        "type": "Element",
                        "namespace": "http://www.portalfiscal.inf.br/nfe",
                        "max_length": 44,
                        "white_space": "preserve",
                        "pattern": r"^(?:[0-9]{6}[0-9A-Z]{12}[0-9]{26})$",
                    },
                )
                ref_ecf: TNFe.InfNFe.Ide.NFref.RefECF | None = field(
                    default=None,
                    metadata={
                        "name": "refECF",
                        "type": "Element",
                        "namespace": "http://www.portalfiscal.inf.br/nfe",
                    },
                )

                @dataclass(kw_only=True)
                class RefNF:
                    """
                    :ivar c_uf: Código da UF do emitente do Documento
                        Fiscal. Utilizar a Tabela do IBGE.
                    :ivar aamm: AAMM da emissão
                    :ivar cnpj: CNPJ do emitente do documento fiscal
                        referenciado
                    :ivar mod: Código do modelo do Documento Fiscal.
                        Utilizar 01 para NF modelo 1/1A e 02 para NF
                        modelo 02
                    :ivar serie: Série do Documento Fiscal, informar
                        zero se inexistente
                    :ivar n_nf: Número do Documento Fiscal
                    """

                    c_uf: TCodUfIBGE = field(
                        metadata={
                            "name": "cUF",
                            "type": "Element",
                            "namespace": "http://www.portalfiscal.inf.br/nfe",
                        }
                    )
                    aamm: str = field(
                        metadata={
                            "name": "AAMM",
                            "type": "Element",
                            "namespace": "http://www.portalfiscal.inf.br/nfe",
                            "white_space": "preserve",
                            "pattern": r"^(?:[0-9]{2}[0]{1}[1-9]{1}|[0-9]{2}[1]{1}[0-2]{1})$",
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
                    mod: RefNFmod = field(
                        metadata={
                            "type": "Element",
                            "namespace": "http://www.portalfiscal.inf.br/nfe",
                            "white_space": "preserve",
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
                    n_nf: str = field(
                        metadata={
                            "name": "nNF",
                            "type": "Element",
                            "namespace": "http://www.portalfiscal.inf.br/nfe",
                            "white_space": "preserve",
                            "pattern": r"^(?:[1-9]{1}[0-9]{0,8})$",
                        }
                    )

                @dataclass(kw_only=True)
                class RefNFP:
                    """
                    :ivar c_uf: Código da UF do emitente do Documento
                        FiscalUtilizar a Tabela do IBGE (Anexo IV -
                        Tabela de UF, Município e País)
                    :ivar aamm: AAMM da emissão da NF de produtor
                    :ivar cnpj: CNPJ do emitente da NF de produtor
                    :ivar cpf: CPF do emitente da NF de produtor
                    :ivar ie: IE do emitente da NF de Produtor
                    :ivar mod: Código do modelo do Documento Fiscal -
                        utilizar 04 para NF de produtor  ou 01 para NF
                        Avulsa
                    :ivar serie: Série do Documento Fiscal, informar
                        zero se inexistentesérie
                    :ivar n_nf: Número do Documento Fiscal - 1 –
                        999999999
                    """

                    c_uf: TCodUfIBGE = field(
                        metadata={
                            "name": "cUF",
                            "type": "Element",
                            "namespace": "http://www.portalfiscal.inf.br/nfe",
                        }
                    )
                    aamm: str = field(
                        metadata={
                            "name": "AAMM",
                            "type": "Element",
                            "namespace": "http://www.portalfiscal.inf.br/nfe",
                            "white_space": "preserve",
                            "pattern": r"^(?:[0-9]{2}[0]{1}[1-9]{1}|[0-9]{2}[1]{1}[0-2]{1})$",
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
                            "pattern": r"^(?:[0-9A-Z]{12}[0-9]{2})$",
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
                    ie: str = field(
                        metadata={
                            "name": "IE",
                            "type": "Element",
                            "namespace": "http://www.portalfiscal.inf.br/nfe",
                            "max_length": 14,
                            "white_space": "preserve",
                            "pattern": r"^(?:ISENTO|[0-9]{2,14})$",
                        }
                    )
                    mod: RefNFPmod = field(
                        metadata={
                            "type": "Element",
                            "namespace": "http://www.portalfiscal.inf.br/nfe",
                            "white_space": "preserve",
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
                    n_nf: str = field(
                        metadata={
                            "name": "nNF",
                            "type": "Element",
                            "namespace": "http://www.portalfiscal.inf.br/nfe",
                            "white_space": "preserve",
                            "pattern": r"^(?:[1-9]{1}[0-9]{0,8})$",
                        }
                    )

                @dataclass(kw_only=True)
                class RefECF:
                    """
                    :ivar mod: Código do modelo do Documento Fiscal
                        Preencher com "2B", quando se tratar de Cupom
                        Fiscal emitido por máquina registradora (não
                        ECF), com "2C", quando se tratar de Cupom Fiscal
                        PDV, ou "2D", quando se tratar de Cupom Fiscal
                        (emitido por ECF)
                    :ivar n_ecf: Informar o número de ordem seqüencial
                        do ECF que emitiu o Cupom Fiscal vinculado à
                        NF-e
                    :ivar n_coo: Informar o Número do Contador de Ordem
                        de Operação - COO vinculado à NF-e
                    """

                    mod: RefECFmod = field(
                        metadata={
                            "type": "Element",
                            "namespace": "http://www.portalfiscal.inf.br/nfe",
                            "white_space": "preserve",
                        }
                    )
                    n_ecf: str = field(
                        metadata={
                            "name": "nECF",
                            "type": "Element",
                            "namespace": "http://www.portalfiscal.inf.br/nfe",
                            "white_space": "preserve",
                            "pattern": r"^(?:[0-9]{1,3})$",
                        }
                    )
                    n_coo: str = field(
                        metadata={
                            "name": "nCOO",
                            "type": "Element",
                            "namespace": "http://www.portalfiscal.inf.br/nfe",
                            "white_space": "preserve",
                            "pattern": r"^(?:[0-9]{1,6})$",
                        }
                    )

            @dataclass(kw_only=True)
            class GPagAntecipado:
                """
                :ivar ref_nfe: Chave de acesso da NF-e de antecipação de
                    pagamento
                """

                ref_nfe: list[str] = field(
                    default_factory=list,
                    metadata={
                        "name": "refNFe",
                        "type": "Element",
                        "namespace": "http://www.portalfiscal.inf.br/nfe",
                        "min_occurs": 1,
                        "max_occurs": 99,
                        "max_length": 44,
                        "white_space": "preserve",
                        "pattern": r"^(?:[0-9]{6}[0-9A-Z]{12}[0-9]{26})$",
                    },
                )

        @dataclass(kw_only=True)
        class Emit:
            """
            :ivar cnpj: Número do CNPJ do emitente
            :ivar cpf: Número do CPF do emitente
            :ivar x_nome: Razão Social ou Nome do emitente
            :ivar x_fant: Nome fantasia
            :ivar ender_emit: Endereço do emitente
            :ivar ie: Inscrição Estadual do Emitente
            :ivar iest: Inscricao Estadual do Substituto Tributário
            :ivar im: Inscrição Municipal
            :ivar cnae: CNAE Fiscal
            :ivar crt: Código de Regime Tributário. Este campo será
                obrigatoriamente preenchido com: 1 – Simples Nacional; 2
                – Simples Nacional – excesso de sublimite de receita
                bruta; 3 – Regime Normal. 4 - Simples Nacional -
                Microempreendedor individual - MEI
            :ivar tp_regime_ibscbs: Tipo de Regime de Apuração do IBS e
                da CBS: 1 - Contribuinte do Simples Nacional (CRT=1 ou
                2) com opção pelo regime regular do IBS e da CBS; 2 -
                Contribuinte do Regime Normal (CRT=3) com opção pendente
                pelo CRT="1-Simples Nacional" sem regime regular do IBS
                e da CBS; 3 - Contribuinte do Regime Normal (CRT=3) com
                opção pendente pelo CRT="2-Simples Nacional, excesso
                sublimite de receita bruta" sem regime regular do IBS e
                da CBS; 4 - Contribuinte do Regime Normal (CRT=3) com
                opção pendente pelo Simples Nacional (CRT=1 ou 2), com
                regime regular do IBS e da CBS.
            :ivar isufemit: Inscrição do emitente na Suframa
            """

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
            x_nome: str = field(
                metadata={
                    "name": "xNome",
                    "type": "Element",
                    "namespace": "http://www.portalfiscal.inf.br/nfe",
                    "min_length": 2,
                    "max_length": 60,
                    "white_space": "preserve",
                    "pattern": r"^(?:[!-ÿ]{1}[ -ÿ]{0,}[!-ÿ]{1}|[!-ÿ]{1})$",
                }
            )
            x_fant: str | None = field(
                default=None,
                metadata={
                    "name": "xFant",
                    "type": "Element",
                    "namespace": "http://www.portalfiscal.inf.br/nfe",
                    "min_length": 1,
                    "max_length": 60,
                    "white_space": "preserve",
                    "pattern": r"^(?:[!-ÿ]{1}[ -ÿ]{0,}[!-ÿ]{1}|[!-ÿ]{1})$",
                },
            )
            ender_emit: TEnderEmi = field(
                metadata={
                    "name": "enderEmit",
                    "type": "Element",
                    "namespace": "http://www.portalfiscal.inf.br/nfe",
                }
            )
            ie: str | None = field(
                default=None,
                metadata={
                    "name": "IE",
                    "type": "Element",
                    "namespace": "http://www.portalfiscal.inf.br/nfe",
                    "max_length": 14,
                    "white_space": "preserve",
                    "pattern": r"^(?:[0-9]{2,14}|ISENTO)$",
                },
            )
            iest: str | None = field(
                default=None,
                metadata={
                    "name": "IEST",
                    "type": "Element",
                    "namespace": "http://www.portalfiscal.inf.br/nfe",
                    "max_length": 14,
                    "white_space": "preserve",
                    "pattern": r"^(?:[0-9]{2,14})$",
                },
            )
            im: str | None = field(
                default=None,
                metadata={
                    "name": "IM",
                    "type": "Element",
                    "namespace": "http://www.portalfiscal.inf.br/nfe",
                    "min_length": 1,
                    "max_length": 15,
                    "white_space": "preserve",
                    "pattern": r"^(?:[!-ÿ]{1}[ -ÿ]{0,}[!-ÿ]{1}|[!-ÿ]{1})$",
                },
            )
            cnae: str | None = field(
                default=None,
                metadata={
                    "name": "CNAE",
                    "type": "Element",
                    "namespace": "http://www.portalfiscal.inf.br/nfe",
                    "white_space": "preserve",
                    "pattern": r"^(?:[0-9]{7})$",
                },
            )
            crt: EmitCRT = field(
                metadata={
                    "name": "CRT",
                    "type": "Element",
                    "namespace": "http://www.portalfiscal.inf.br/nfe",
                    "white_space": "preserve",
                }
            )
            tp_regime_ibscbs: EmittpRegimeIBSCBS | None = field(
                default=None,
                metadata={
                    "name": "tpRegimeIBSCBS",
                    "type": "Element",
                    "namespace": "http://www.portalfiscal.inf.br/nfe",
                    "white_space": "preserve",
                },
            )
            isufemit: str | None = field(
                default=None,
                metadata={
                    "name": "ISUFEmit",
                    "type": "Element",
                    "namespace": "http://www.portalfiscal.inf.br/nfe",
                    "white_space": "preserve",
                    "pattern": r"^(?:[0-9]{8,9})$",
                },
            )

        @dataclass(kw_only=True)
        class Avulsa:
            """
            :ivar cnpj: CNPJ do Órgão emissor
            :ivar x_orgao: Órgão emitente
            :ivar matr: Matrícula do agente
            :ivar x_agente: Nome do agente
            :ivar fone: Telefone
            :ivar uf: Sigla da Unidade da Federação
            :ivar n_dar: Número do Documento de Arrecadação de Receita
            :ivar d_emi: Data de emissão do DAR (AAAA-MM-DD)
            :ivar v_dar: Valor Total constante no DAR
            :ivar rep_emi: Repartição Fiscal emitente
            :ivar d_pag: Data de pagamento do DAR (AAAA-MM-DD)
            """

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
            x_orgao: str = field(
                metadata={
                    "name": "xOrgao",
                    "type": "Element",
                    "namespace": "http://www.portalfiscal.inf.br/nfe",
                    "min_length": 1,
                    "max_length": 60,
                    "white_space": "preserve",
                    "pattern": r"^(?:[!-ÿ]{1}[ -ÿ]{0,}[!-ÿ]{1}|[!-ÿ]{1})$",
                }
            )
            matr: str = field(
                metadata={
                    "type": "Element",
                    "namespace": "http://www.portalfiscal.inf.br/nfe",
                    "min_length": 1,
                    "max_length": 60,
                    "white_space": "preserve",
                    "pattern": r"^(?:[!-ÿ]{1}[ -ÿ]{0,}[!-ÿ]{1}|[!-ÿ]{1})$",
                }
            )
            x_agente: str = field(
                metadata={
                    "name": "xAgente",
                    "type": "Element",
                    "namespace": "http://www.portalfiscal.inf.br/nfe",
                    "min_length": 1,
                    "max_length": 60,
                    "white_space": "preserve",
                    "pattern": r"^(?:[!-ÿ]{1}[ -ÿ]{0,}[!-ÿ]{1}|[!-ÿ]{1})$",
                }
            )
            fone: str | None = field(
                default=None,
                metadata={
                    "type": "Element",
                    "namespace": "http://www.portalfiscal.inf.br/nfe",
                    "white_space": "preserve",
                    "pattern": r"^(?:[0-9]{6,14})$",
                },
            )
            uf: TUfEmi = field(
                metadata={
                    "name": "UF",
                    "type": "Element",
                    "namespace": "http://www.portalfiscal.inf.br/nfe",
                }
            )
            n_dar: str | None = field(
                default=None,
                metadata={
                    "name": "nDAR",
                    "type": "Element",
                    "namespace": "http://www.portalfiscal.inf.br/nfe",
                    "min_length": 1,
                    "max_length": 60,
                    "white_space": "preserve",
                    "pattern": r"^(?:[!-ÿ]{1}[ -ÿ]{0,}[!-ÿ]{1}|[!-ÿ]{1})$",
                },
            )
            d_emi: str | None = field(
                default=None,
                metadata={
                    "name": "dEmi",
                    "type": "Element",
                    "namespace": "http://www.portalfiscal.inf.br/nfe",
                    "white_space": "preserve",
                    "pattern": r"^(?:(((20(([02468][048])|([13579][26]))-02-29))|(20[0-9][0-9])-((((0[1-9])|(1[0-2]))-((0[1-9])|(1\d)|(2[0-8])))|((((0[13578])|(1[02]))-31)|(((0[1,3-9])|(1[0-2]))-(29|30))))))$",
                },
            )
            v_dar: str | None = field(
                default=None,
                metadata={
                    "name": "vDAR",
                    "type": "Element",
                    "namespace": "http://www.portalfiscal.inf.br/nfe",
                    "white_space": "preserve",
                    "pattern": r"^(?:0|0\.[0-9]{2}|[1-9]{1}[0-9]{0,12}(\.[0-9]{2})?)$",
                },
            )
            rep_emi: str = field(
                metadata={
                    "name": "repEmi",
                    "type": "Element",
                    "namespace": "http://www.portalfiscal.inf.br/nfe",
                    "min_length": 1,
                    "max_length": 60,
                    "white_space": "preserve",
                    "pattern": r"^(?:[!-ÿ]{1}[ -ÿ]{0,}[!-ÿ]{1}|[!-ÿ]{1})$",
                }
            )
            d_pag: str | None = field(
                default=None,
                metadata={
                    "name": "dPag",
                    "type": "Element",
                    "namespace": "http://www.portalfiscal.inf.br/nfe",
                    "white_space": "preserve",
                    "pattern": r"^(?:(((20(([02468][048])|([13579][26]))-02-29))|(20[0-9][0-9])-((((0[1-9])|(1[0-2]))-((0[1-9])|(1\d)|(2[0-8])))|((((0[13578])|(1[02]))-31)|(((0[1,3-9])|(1[0-2]))-(29|30))))))$",
                },
            )

        @dataclass(kw_only=True)
        class Dest:
            """
            :ivar cnpj: Número do CNPJ
            :ivar cpf: Número do CPF
            :ivar id_estrangeiro: Identificador do destinatário, em caso
                de comprador estrangeiro
            :ivar x_nome: Razão Social ou nome do destinatário
            :ivar ender_dest: Dados do endereço
            :ivar ind_iedest: Indicador da IE do destinatário: 1 –
                Contribuinte ICMSpagamento à vista; 2 – Contribuinte
                isento de inscrição; 9 – Não Contribuinte
            :ivar ie: Inscrição Estadual (obrigatório nas operações com
                contribuintes do ICMS)
            :ivar isuf: Inscrição na SUFRAMA (Obrigatório nas operações
                com as áreas com benefícios de incentivos fiscais sob
                controle da SUFRAMA) PL_005d - 11/08/09 - alterado para
                aceitar 8 ou 9 dígitos
            :ivar im: Inscrição Municipal do tomador do serviço
            :ivar email: Informar o e-mail do destinatário. O campo pode
                ser utilizado para informar o e-mail de recepção da NF-e
                indicada pelo destinatário
            """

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
            id_estrangeiro: str | None = field(
                default=None,
                metadata={
                    "name": "idEstrangeiro",
                    "type": "Element",
                    "namespace": "http://www.portalfiscal.inf.br/nfe",
                    "white_space": "preserve",
                    "pattern": r"^(?:([!-ÿ]{0}|[!-ÿ]{5,20})?)$",
                },
            )
            x_nome: str | None = field(
                default=None,
                metadata={
                    "name": "xNome",
                    "type": "Element",
                    "namespace": "http://www.portalfiscal.inf.br/nfe",
                    "min_length": 2,
                    "max_length": 60,
                    "white_space": "preserve",
                    "pattern": r"^(?:[!-ÿ]{1}[ -ÿ]{0,}[!-ÿ]{1}|[!-ÿ]{1})$",
                },
            )
            ender_dest: TEndereco | None = field(
                default=None,
                metadata={
                    "name": "enderDest",
                    "type": "Element",
                    "namespace": "http://www.portalfiscal.inf.br/nfe",
                },
            )
            ind_iedest: DestindIEDest = field(
                metadata={
                    "name": "indIEDest",
                    "type": "Element",
                    "namespace": "http://www.portalfiscal.inf.br/nfe",
                    "white_space": "preserve",
                }
            )
            ie: str | None = field(
                default=None,
                metadata={
                    "name": "IE",
                    "type": "Element",
                    "namespace": "http://www.portalfiscal.inf.br/nfe",
                    "max_length": 14,
                    "white_space": "preserve",
                    "pattern": r"^(?:[0-9]{2,14})$",
                },
            )
            isuf: str | None = field(
                default=None,
                metadata={
                    "name": "ISUF",
                    "type": "Element",
                    "namespace": "http://www.portalfiscal.inf.br/nfe",
                    "white_space": "preserve",
                    "pattern": r"^(?:[0-9]{8,9})$",
                },
            )
            im: str | None = field(
                default=None,
                metadata={
                    "name": "IM",
                    "type": "Element",
                    "namespace": "http://www.portalfiscal.inf.br/nfe",
                    "min_length": 1,
                    "max_length": 15,
                    "white_space": "preserve",
                    "pattern": r"^(?:[!-ÿ]{1}[ -ÿ]{0,}[!-ÿ]{1}|[!-ÿ]{1})$",
                },
            )
            email: str | None = field(
                default=None,
                metadata={
                    "type": "Element",
                    "namespace": "http://www.portalfiscal.inf.br/nfe",
                    "min_length": 1,
                    "max_length": 60,
                    "white_space": "preserve",
                    "pattern": r"^(?:[!-ÿ]{1}[ -ÿ]{0,}[!-ÿ]{1}|[!-ÿ]{1})$",
                },
            )

        @dataclass(kw_only=True)
        class AutXML:
            """
            :ivar cnpj: CNPJ Autorizado
            :ivar cpf: CPF Autorizado
            """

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

        @dataclass(kw_only=True)
        class Det:
            """
            :ivar prod: Dados dos produtos e serviços da NF-e
            :ivar imposto: Tributos incidentes nos produtos ou serviços
                da NF-e
            :ivar imposto_devol:
            :ivar inf_ad_prod: Informações adicionais do produto (norma
                referenciada, informações complementares, etc)
            :ivar obs_item: Grupo de observações de uso livre (para o
                item da NF-e)
            :ivar v_item: Valor total do Item, correspondente à sua
                participação no total da nota. A soma dos itens deverá
                corresponder ao total da nota.
            :ivar dfe_referenciado: Referenciamento de item de outros
                DFe
            :ivar n_item: Número do item do NF
            """

            prod: TNFe.InfNFe.Det.Prod = field(
                metadata={
                    "type": "Element",
                    "namespace": "http://www.portalfiscal.inf.br/nfe",
                }
            )
            imposto: TNFe.InfNFe.Det.Imposto = field(
                metadata={
                    "type": "Element",
                    "namespace": "http://www.portalfiscal.inf.br/nfe",
                }
            )
            imposto_devol: TNFe.InfNFe.Det.ImpostoDevol | None = field(
                default=None,
                metadata={
                    "name": "impostoDevol",
                    "type": "Element",
                    "namespace": "http://www.portalfiscal.inf.br/nfe",
                },
            )
            inf_ad_prod: str | None = field(
                default=None,
                metadata={
                    "name": "infAdProd",
                    "type": "Element",
                    "namespace": "http://www.portalfiscal.inf.br/nfe",
                    "min_length": 1,
                    "max_length": 500,
                    "white_space": "preserve",
                    "pattern": r"^(?:[!-ÿ]{1}[ -ÿ]{0,}[!-ÿ]{1}|[!-ÿ]{1})$",
                },
            )
            obs_item: TNFe.InfNFe.Det.ObsItem | None = field(
                default=None,
                metadata={
                    "name": "obsItem",
                    "type": "Element",
                    "namespace": "http://www.portalfiscal.inf.br/nfe",
                },
            )
            v_item: str | None = field(
                default=None,
                metadata={
                    "name": "vItem",
                    "type": "Element",
                    "namespace": "http://www.portalfiscal.inf.br/nfe",
                    "white_space": "preserve",
                    "pattern": r"^(?:0|0\.[0-9]{2}|[1-9]{1}[0-9]{0,12}(\.[0-9]{2})?)$",
                },
            )
            dfe_referenciado: TNFe.InfNFe.Det.DFeReferenciado | None = field(
                default=None,
                metadata={
                    "name": "DFeReferenciado",
                    "type": "Element",
                    "namespace": "http://www.portalfiscal.inf.br/nfe",
                },
            )
            n_item: str = field(
                metadata={
                    "name": "nItem",
                    "type": "Attribute",
                    "white_space": "preserve",
                    "pattern": r"^(?:[1-9]{1}[0-9]{0,1}|[1-8]{1}[0-9]{2}|[9]{1}[0-8]{1}[0-9]{1}|[9]{1}[9]{1}[0]{1})$",
                }
            )

            @dataclass(kw_only=True)
            class Prod:
                """
                :ivar c_prod: Código do produto ou serviço. Preencher
                    com CFOP caso se trate de itens não relacionados com
                    mercadorias/produto e que o contribuinte não possua
                    codificação própria Formato ”CFOP9999”.
                :ivar c_ean: GTIN (Global Trade Item Number) do produto,
                    antigo código EAN ou código de barras
                :ivar c_barra: Codigo de barras diferente do padrão GTIN
                :ivar x_prod: Descrição do produto ou serviço
                :ivar ncm: Código NCM (8 posições), será permitida a
                    informação do gênero (posição do capítulo do NCM)
                    quando a operação não for de comércio exterior
                    (importação/exportação) ou o produto não seja
                    tributado pelo IPI. Em caso de item de serviço ou
                    item que não tenham produto (Ex. transferência de
                    crédito, crédito do ativo imobilizado, etc.),
                    informar o código 00 (zeros) (v2.0)
                :ivar nve: Nomenclatura de Valor aduaneio e Estatístico
                :ivar cest: Codigo especificador da Substuicao
                    Tributaria - CEST, que identifica a mercadoria
                    sujeita aos regimes de  substituicao tributária e de
                    antecipação do recolhimento  do imposto
                :ivar ind_escala:
                :ivar cnpjfab: CNPJ do Fabricante da Mercadoria,
                    obrigatório para produto em escala NÃO relevante.
                :ivar c_benef:
                :ivar g_cred: Grupo de informações sobre o
                    CréditoPresumido
                :ivar tp_cred_pres_ibszfm: Classificação para
                    subapuração do IBS na ZFM
                :ivar extipi: Código EX TIPI (3 posições)
                :ivar cfop: Cfop
                :ivar u_com: Unidade comercial
                :ivar q_com: Quantidade Comercial  do produto, alterado
                    para aceitar de 0 a 4 casas decimais e 11 inteiros.
                :ivar v_un_com: Valor unitário de comercialização  -
                    alterado para aceitar 0 a 10 casas decimais e 11
                    inteiros
                :ivar v_prod: Valor bruto do produto ou serviço.
                :ivar v_un_com_liq: Valor Líquido Unitário do Produto ou
                    Serviço (sem tributos)
                :ivar v_prod_liq: Valor Líquido do Produto ou Serviço
                    (sem tributos)
                :ivar c_eantrib: GTIN (Global Trade Item Number) da
                    unidade tributável, antigo código EAN ou código de
                    barras
                :ivar c_barra_trib: Código de barras da unidade
                    tributável diferente do padrão GTIN
                :ivar u_trib: Unidade Tributável
                :ivar q_trib: Quantidade Tributável - alterado para
                    aceitar de 0 a 4 casas decimais e 11 inteiros
                :ivar v_un_trib: Valor unitário de tributação - alterado
                    para aceitar 0 a 10 casas decimais e 11 inteiros
                :ivar v_frete: Valor Total do Frete
                :ivar v_seg: Valor Total do Seguro
                :ivar v_desc: Valor do Desconto
                :ivar v_outro: Outras despesas acessórias
                :ivar ind_tot: Este campo deverá ser preenchido com: 0 –
                    o valor do item (vProd) não compõe o valor total da
                    NF-e (vProd) 1  – o valor do item (vProd) compõe o
                    valor total da NF-e (vProd)
                :ivar ind_bem_movel_usado: Indicador de fornecimento de
                    bem móvel usado: 1-Bem Móvel Usado
                :ivar c_ativ_sn: Código de atividade do Simples
                    Nacional: 01 - Revenda de mercadorias, venda de
                    mercadorias industrializadas pelo contribuinte -
                    Anexo I. 02 - Operações com os demais bens
                    materiais, sem incidência de ICMS – Anexo I. 03 -
                    Venda de mercadorias industrializadas pelo
                    contribuinte, com industrialização incentivada na
                    Zona Franca de Manaus - Anexo II. 04 - Operações com
                    os demais bens materiais, com industrialização
                    incentivada na Zona Franca de Manaus, sem incidência
                    de ICMS - Anexo II. 90 - Operações não Tributáveis.
                    Observação: informar somente quando o emitente for
                    optante do Simples Nacional ou estiver com opção
                    pendente.
                :ivar di: Declaração de Importação (NT 2011/004)
                :ivar det_export: Detalhe da exportação
                :ivar x_ped: pedido de compra - Informação de interesse
                    do emissor para controle do B2B.
                :ivar n_item_ped: Número do Item do Pedido de Compra -
                    Identificação do número do item do pedido de Compra
                :ivar n_fci: Número de controle da FCI - Ficha de
                    Conteúdo de Importação.
                :ivar rastro:
                :ivar inf_prod_nff: Informações mais detalhadas do
                    produto (usada na NFF)
                :ivar inf_prod_emb: Informações mais detalhadas do
                    produto (usada na NFF)
                :ivar veic_prod: Veículos novos
                :ivar med: grupo do detalhamento de Medicamentos e de
                    matérias-primas farmacêuticas
                :ivar arma: Armamentos
                :ivar comb: Informar apenas para operações com
                    combustíveis líquidos
                :ivar n_recopi: Número do RECOPI
                """

                c_prod: str = field(
                    metadata={
                        "name": "cProd",
                        "type": "Element",
                        "namespace": "http://www.portalfiscal.inf.br/nfe",
                        "min_length": 1,
                        "max_length": 60,
                        "white_space": "preserve",
                        "pattern": r"^(?:[!-ÿ]{1}[ -ÿ]{0,}[!-ÿ]{1}|[!-ÿ]{1})$",
                    }
                )
                c_ean: str = field(
                    metadata={
                        "name": "cEAN",
                        "type": "Element",
                        "namespace": "http://www.portalfiscal.inf.br/nfe",
                        "white_space": "preserve",
                        "pattern": r"^(?:SEM GTIN|[0-9]{0}|[0-9]{8}|[0-9]{12,14})$",
                    }
                )
                c_barra: str | None = field(
                    default=None,
                    metadata={
                        "name": "cBarra",
                        "type": "Element",
                        "namespace": "http://www.portalfiscal.inf.br/nfe",
                        "min_length": 3,
                        "max_length": 30,
                        "white_space": "preserve",
                        "pattern": r"^(?:[!-ÿ]{1}[ -ÿ]{0,}[!-ÿ]{1}|[!-ÿ]{1})$",
                    },
                )
                x_prod: str = field(
                    metadata={
                        "name": "xProd",
                        "type": "Element",
                        "namespace": "http://www.portalfiscal.inf.br/nfe",
                        "min_length": 1,
                        "max_length": 120,
                        "white_space": "preserve",
                        "pattern": r"^(?:[!-ÿ]{1}[ -ÿ]{0,}[!-ÿ]{1}|[!-ÿ]{1})$",
                    }
                )
                ncm: str = field(
                    metadata={
                        "name": "NCM",
                        "type": "Element",
                        "namespace": "http://www.portalfiscal.inf.br/nfe",
                        "white_space": "preserve",
                        "pattern": r"^(?:[0-9]{2}|[0-9]{8})$",
                    }
                )
                nve: list[str] = field(
                    default_factory=list,
                    metadata={
                        "name": "NVE",
                        "type": "Element",
                        "namespace": "http://www.portalfiscal.inf.br/nfe",
                        "max_occurs": 8,
                        "white_space": "preserve",
                        "pattern": r"^(?:[A-Z]{2}[0-9]{4})$",
                    },
                )
                cest: str | None = field(
                    default=None,
                    metadata={
                        "name": "CEST",
                        "type": "Element",
                        "namespace": "http://www.portalfiscal.inf.br/nfe",
                        "white_space": "preserve",
                        "pattern": r"^(?:[0-9]{7})$",
                    },
                )
                ind_escala: ProdindEscala | None = field(
                    default=None,
                    metadata={
                        "name": "indEscala",
                        "type": "Element",
                        "namespace": "http://www.portalfiscal.inf.br/nfe",
                    },
                )
                cnpjfab: str | None = field(
                    default=None,
                    metadata={
                        "name": "CNPJFab",
                        "type": "Element",
                        "namespace": "http://www.portalfiscal.inf.br/nfe",
                        "max_length": 14,
                        "white_space": "preserve",
                        "pattern": r"^(?:[0-9A-Z]{12}[0-9]{2})$",
                    },
                )
                c_benef: str | None = field(
                    default=None,
                    metadata={
                        "name": "cBenef",
                        "type": "Element",
                        "namespace": "http://www.portalfiscal.inf.br/nfe",
                        "white_space": "preserve",
                        "pattern": r"^(?:([!-ÿ]{8}|[!-ÿ]{10}|SEM CBENEF)?)$",
                    },
                )
                g_cred: list[TNFe.InfNFe.Det.Prod.GCred] = field(
                    default_factory=list,
                    metadata={
                        "name": "gCred",
                        "type": "Element",
                        "namespace": "http://www.portalfiscal.inf.br/nfe",
                        "max_occurs": 4,
                    },
                )
                tp_cred_pres_ibszfm: TTpCredPresIBSZFM | None = field(
                    default=None,
                    metadata={
                        "name": "tpCredPresIBSZFM",
                        "type": "Element",
                        "namespace": "http://www.portalfiscal.inf.br/nfe",
                    },
                )
                extipi: str | None = field(
                    default=None,
                    metadata={
                        "name": "EXTIPI",
                        "type": "Element",
                        "namespace": "http://www.portalfiscal.inf.br/nfe",
                        "white_space": "preserve",
                        "pattern": r"^(?:[0-9]{2,3})$",
                    },
                )
                cfop: str = field(
                    metadata={
                        "name": "CFOP",
                        "type": "Element",
                        "namespace": "http://www.portalfiscal.inf.br/nfe",
                        "white_space": "preserve",
                        "pattern": r"^(?:[1,2,3,5,6,7]{1}[0-9]{3})$",
                    }
                )
                u_com: str = field(
                    metadata={
                        "name": "uCom",
                        "type": "Element",
                        "namespace": "http://www.portalfiscal.inf.br/nfe",
                        "min_length": 1,
                        "max_length": 6,
                        "white_space": "preserve",
                        "pattern": r"^(?:[!-ÿ]{1}[ -ÿ]{0,}[!-ÿ]{1}|[!-ÿ]{1})$",
                    }
                )
                q_com: str = field(
                    metadata={
                        "name": "qCom",
                        "type": "Element",
                        "namespace": "http://www.portalfiscal.inf.br/nfe",
                        "white_space": "preserve",
                        "pattern": r"^(?:0|0\.[0-9]{1,4}|[1-9]{1}[0-9]{0,10}|[1-9]{1}[0-9]{0,10}(\.[0-9]{1,4})?)$",
                    }
                )
                v_un_com: str = field(
                    metadata={
                        "name": "vUnCom",
                        "type": "Element",
                        "namespace": "http://www.portalfiscal.inf.br/nfe",
                        "white_space": "preserve",
                        "pattern": r"^(?:0|0\.[0-9]{1,10}|[1-9]{1}[0-9]{0,10}|[1-9]{1}[0-9]{0,10}(\.[0-9]{1,10})?)$",
                    }
                )
                v_prod: str = field(
                    metadata={
                        "name": "vProd",
                        "type": "Element",
                        "namespace": "http://www.portalfiscal.inf.br/nfe",
                        "white_space": "preserve",
                        "pattern": r"^(?:0|0\.[0-9]{2}|[1-9]{1}[0-9]{0,12}(\.[0-9]{2})?)$",
                    }
                )
                v_un_com_liq: str | None = field(
                    default=None,
                    metadata={
                        "name": "vUnComLiq",
                        "type": "Element",
                        "namespace": "http://www.portalfiscal.inf.br/nfe",
                        "white_space": "preserve",
                        "pattern": r"^(?:0|0\.[0-9]{1,10}|[1-9]{1}[0-9]{0,10}|[1-9]{1}[0-9]{0,10}(\.[0-9]{1,10})?)$",
                    },
                )
                v_prod_liq: str | None = field(
                    default=None,
                    metadata={
                        "name": "vProdLiq",
                        "type": "Element",
                        "namespace": "http://www.portalfiscal.inf.br/nfe",
                        "white_space": "preserve",
                        "pattern": r"^(?:0|0\.[0-9]{2}|[1-9]{1}[0-9]{0,12}(\.[0-9]{2})?)$",
                    },
                )
                c_eantrib: str = field(
                    metadata={
                        "name": "cEANTrib",
                        "type": "Element",
                        "namespace": "http://www.portalfiscal.inf.br/nfe",
                        "white_space": "preserve",
                        "pattern": r"^(?:SEM GTIN|[0-9]{0}|[0-9]{8}|[0-9]{12,14})$",
                    }
                )
                c_barra_trib: str | None = field(
                    default=None,
                    metadata={
                        "name": "cBarraTrib",
                        "type": "Element",
                        "namespace": "http://www.portalfiscal.inf.br/nfe",
                        "min_length": 3,
                        "max_length": 30,
                        "white_space": "preserve",
                        "pattern": r"^(?:[!-ÿ]{1}[ -ÿ]{0,}[!-ÿ]{1}|[!-ÿ]{1})$",
                    },
                )
                u_trib: str = field(
                    metadata={
                        "name": "uTrib",
                        "type": "Element",
                        "namespace": "http://www.portalfiscal.inf.br/nfe",
                        "min_length": 1,
                        "max_length": 6,
                        "white_space": "preserve",
                        "pattern": r"^(?:[!-ÿ]{1}[ -ÿ]{0,}[!-ÿ]{1}|[!-ÿ]{1})$",
                    }
                )
                q_trib: str = field(
                    metadata={
                        "name": "qTrib",
                        "type": "Element",
                        "namespace": "http://www.portalfiscal.inf.br/nfe",
                        "white_space": "preserve",
                        "pattern": r"^(?:0|0\.[0-9]{1,4}|[1-9]{1}[0-9]{0,10}|[1-9]{1}[0-9]{0,10}(\.[0-9]{1,4})?)$",
                    }
                )
                v_un_trib: str = field(
                    metadata={
                        "name": "vUnTrib",
                        "type": "Element",
                        "namespace": "http://www.portalfiscal.inf.br/nfe",
                        "white_space": "preserve",
                        "pattern": r"^(?:0|0\.[0-9]{1,10}|[1-9]{1}[0-9]{0,10}|[1-9]{1}[0-9]{0,10}(\.[0-9]{1,10})?)$",
                    }
                )
                v_frete: str | None = field(
                    default=None,
                    metadata={
                        "name": "vFrete",
                        "type": "Element",
                        "namespace": "http://www.portalfiscal.inf.br/nfe",
                        "white_space": "preserve",
                        "pattern": r"^(?:0\.[0-9]{1}[1-9]{1}|0\.[1-9]{1}[0-9]{1}|[1-9]{1}[0-9]{0,12}(\.[0-9]{2})?)$",
                    },
                )
                v_seg: str | None = field(
                    default=None,
                    metadata={
                        "name": "vSeg",
                        "type": "Element",
                        "namespace": "http://www.portalfiscal.inf.br/nfe",
                        "white_space": "preserve",
                        "pattern": r"^(?:0\.[0-9]{1}[1-9]{1}|0\.[1-9]{1}[0-9]{1}|[1-9]{1}[0-9]{0,12}(\.[0-9]{2})?)$",
                    },
                )
                v_desc: str | None = field(
                    default=None,
                    metadata={
                        "name": "vDesc",
                        "type": "Element",
                        "namespace": "http://www.portalfiscal.inf.br/nfe",
                        "white_space": "preserve",
                        "pattern": r"^(?:0\.[0-9]{1}[1-9]{1}|0\.[1-9]{1}[0-9]{1}|[1-9]{1}[0-9]{0,12}(\.[0-9]{2})?)$",
                    },
                )
                v_outro: str | None = field(
                    default=None,
                    metadata={
                        "name": "vOutro",
                        "type": "Element",
                        "namespace": "http://www.portalfiscal.inf.br/nfe",
                        "white_space": "preserve",
                        "pattern": r"^(?:0\.[0-9]{1}[1-9]{1}|0\.[1-9]{1}[0-9]{1}|[1-9]{1}[0-9]{0,12}(\.[0-9]{2})?)$",
                    },
                )
                ind_tot: ProdindTot = field(
                    metadata={
                        "name": "indTot",
                        "type": "Element",
                        "namespace": "http://www.portalfiscal.inf.br/nfe",
                        "white_space": "preserve",
                    }
                )
                ind_bem_movel_usado: ProdindBemMovelUsado | None = field(
                    default=None,
                    metadata={
                        "name": "indBemMovelUsado",
                        "type": "Element",
                        "namespace": "http://www.portalfiscal.inf.br/nfe",
                        "white_space": "preserve",
                    },
                )
                c_ativ_sn: ProdcAtivSN | None = field(
                    default=None,
                    metadata={
                        "name": "cAtivSN",
                        "type": "Element",
                        "namespace": "http://www.portalfiscal.inf.br/nfe",
                        "white_space": "preserve",
                    },
                )
                di: list[TNFe.InfNFe.Det.Prod.DI] = field(
                    default_factory=list,
                    metadata={
                        "name": "DI",
                        "type": "Element",
                        "namespace": "http://www.portalfiscal.inf.br/nfe",
                        "max_occurs": 100,
                    },
                )
                det_export: list[TNFe.InfNFe.Det.Prod.DetExport] = field(
                    default_factory=list,
                    metadata={
                        "name": "detExport",
                        "type": "Element",
                        "namespace": "http://www.portalfiscal.inf.br/nfe",
                        "max_occurs": 500,
                    },
                )
                x_ped: str | None = field(
                    default=None,
                    metadata={
                        "name": "xPed",
                        "type": "Element",
                        "namespace": "http://www.portalfiscal.inf.br/nfe",
                        "min_length": 1,
                        "max_length": 15,
                        "white_space": "preserve",
                        "pattern": r"^(?:[!-ÿ]{1}[ -ÿ]{0,}[!-ÿ]{1}|[!-ÿ]{1})$",
                    },
                )
                n_item_ped: str | None = field(
                    default=None,
                    metadata={
                        "name": "nItemPed",
                        "type": "Element",
                        "namespace": "http://www.portalfiscal.inf.br/nfe",
                        "white_space": "preserve",
                        "pattern": r"^(?:[0-9]{1,6})$",
                    },
                )
                n_fci: str | None = field(
                    default=None,
                    metadata={
                        "name": "nFCI",
                        "type": "Element",
                        "namespace": "http://www.portalfiscal.inf.br/nfe",
                        "white_space": "preserve",
                        "pattern": r"^(?:[A-F0-9]{8}-[A-F0-9]{4}-[A-F0-9]{4}-[A-F0-9]{4}-[A-F0-9]{12})$",
                    },
                )
                rastro: list[TNFe.InfNFe.Det.Prod.Rastro] = field(
                    default_factory=list,
                    metadata={
                        "type": "Element",
                        "namespace": "http://www.portalfiscal.inf.br/nfe",
                        "max_occurs": 500,
                    },
                )
                inf_prod_nff: TNFe.InfNFe.Det.Prod.InfProdNFF | None = field(
                    default=None,
                    metadata={
                        "name": "infProdNFF",
                        "type": "Element",
                        "namespace": "http://www.portalfiscal.inf.br/nfe",
                    },
                )
                inf_prod_emb: TNFe.InfNFe.Det.Prod.InfProdEmb | None = field(
                    default=None,
                    metadata={
                        "name": "infProdEmb",
                        "type": "Element",
                        "namespace": "http://www.portalfiscal.inf.br/nfe",
                    },
                )
                veic_prod: TNFe.InfNFe.Det.Prod.VeicProd | None = field(
                    default=None,
                    metadata={
                        "name": "veicProd",
                        "type": "Element",
                        "namespace": "http://www.portalfiscal.inf.br/nfe",
                    },
                )
                med: TNFe.InfNFe.Det.Prod.Med | None = field(
                    default=None,
                    metadata={
                        "type": "Element",
                        "namespace": "http://www.portalfiscal.inf.br/nfe",
                    },
                )
                arma: list[TNFe.InfNFe.Det.Prod.Arma] = field(
                    default_factory=list,
                    metadata={
                        "type": "Element",
                        "namespace": "http://www.portalfiscal.inf.br/nfe",
                        "max_occurs": 500,
                    },
                )
                comb: TNFe.InfNFe.Det.Prod.Comb | None = field(
                    default=None,
                    metadata={
                        "type": "Element",
                        "namespace": "http://www.portalfiscal.inf.br/nfe",
                    },
                )
                n_recopi: str | None = field(
                    default=None,
                    metadata={
                        "name": "nRECOPI",
                        "type": "Element",
                        "namespace": "http://www.portalfiscal.inf.br/nfe",
                        "max_length": 20,
                        "white_space": "preserve",
                        "pattern": r"^(?:[0-9]{20})$",
                    },
                )

                @dataclass(kw_only=True)
                class GCred:
                    """
                    :ivar c_cred_presumido: Código de Benefício Fiscal
                        de Crédito Presumido na UF aplicado ao item
                    :ivar p_cred_presumido: Percentual do Crédito
                        Presumido
                    :ivar v_cred_presumido: Valor do Crédito Presumido
                    """

                    c_cred_presumido: str = field(
                        metadata={
                            "name": "cCredPresumido",
                            "type": "Element",
                            "namespace": "http://www.portalfiscal.inf.br/nfe",
                            "white_space": "preserve",
                            "pattern": r"^(?:[!-ÿ]{8}|[!-ÿ]{10})$",
                        }
                    )
                    p_cred_presumido: str = field(
                        metadata={
                            "name": "pCredPresumido",
                            "type": "Element",
                            "namespace": "http://www.portalfiscal.inf.br/nfe",
                            "white_space": "preserve",
                            "pattern": r"^(?:0|0\.[0-9]{2,4}|[1-9]{1}[0-9]{0,2}(\.[0-9]{2,4})?)$",
                        }
                    )
                    v_cred_presumido: str = field(
                        metadata={
                            "name": "vCredPresumido",
                            "type": "Element",
                            "namespace": "http://www.portalfiscal.inf.br/nfe",
                            "white_space": "preserve",
                            "pattern": r"^(?:0|0\.[0-9]{2}|[1-9]{1}[0-9]{0,12}(\.[0-9]{2})?)$",
                        }
                    )

                @dataclass(kw_only=True)
                class DI:
                    """
                    :ivar n_di: Número do Documento de Importação (DI,
                        DSI, DIRE, DUImp) (NT2011/004)
                    :ivar d_di: Data de registro da DI/DSI/DA (AAAA-MM-
                        DD)
                    :ivar x_loc_desemb: Local do desembaraço aduaneiro
                    :ivar ufdesemb: UF onde ocorreu o desembaraço
                        aduaneiro
                    :ivar d_desemb: Data do desembaraço aduaneiro (AAAA-
                        MM-DD)
                    :ivar tp_via_transp: Via de transporte internacional
                        informada na DI ou na Declaração Única de
                        Importação (DUImp):
                        1-Maritima;2-Fluvial;3-Lacustre;4-Aerea;5-Postal;6-Ferroviaria;7-Rodoviaria;8-Conduto;9-Meios
                        Proprios;10-Entrada/Saida Ficta;
                        11-Courier;12-Em maos;13-Por reboque.
                    :ivar v_afrmm: Valor Adicional ao frete para
                        renovação de marinha mercante
                    :ivar tp_intermedio: Forma de Importação quanto a
                        intermediação 1-por conta propria;2-por conta e
                        ordem;3-encomenda
                    :ivar cnpj: CNPJ do adquirente ou do encomendante
                    :ivar cpf: CPF do adquirente ou do encomendante
                    :ivar ufterceiro: Sigla da UF do adquirente ou do
                        encomendante
                    :ivar c_exportador: Código do exportador (usado nos
                        sistemas internos de informação do emitente da
                        NF-e)
                    :ivar adi: Adições (NT 2011/004)
                    """

                    n_di: str = field(
                        metadata={
                            "name": "nDI",
                            "type": "Element",
                            "namespace": "http://www.portalfiscal.inf.br/nfe",
                            "min_length": 1,
                            "max_length": 15,
                            "white_space": "preserve",
                            "pattern": r"^(?:[!-ÿ]{1}[ -ÿ]{0,}[!-ÿ]{1}|[!-ÿ]{1})$",
                        }
                    )
                    d_di: str = field(
                        metadata={
                            "name": "dDI",
                            "type": "Element",
                            "namespace": "http://www.portalfiscal.inf.br/nfe",
                            "white_space": "preserve",
                            "pattern": r"^(?:(((20(([02468][048])|([13579][26]))-02-29))|(20[0-9][0-9])-((((0[1-9])|(1[0-2]))-((0[1-9])|(1\d)|(2[0-8])))|((((0[13578])|(1[02]))-31)|(((0[1,3-9])|(1[0-2]))-(29|30))))))$",
                        }
                    )
                    x_loc_desemb: str = field(
                        metadata={
                            "name": "xLocDesemb",
                            "type": "Element",
                            "namespace": "http://www.portalfiscal.inf.br/nfe",
                            "min_length": 1,
                            "max_length": 60,
                            "white_space": "preserve",
                            "pattern": r"^(?:[!-ÿ]{1}[ -ÿ]{0,}[!-ÿ]{1}|[!-ÿ]{1})$",
                        }
                    )
                    ufdesemb: TUfEmi = field(
                        metadata={
                            "name": "UFDesemb",
                            "type": "Element",
                            "namespace": "http://www.portalfiscal.inf.br/nfe",
                        }
                    )
                    d_desemb: str = field(
                        metadata={
                            "name": "dDesemb",
                            "type": "Element",
                            "namespace": "http://www.portalfiscal.inf.br/nfe",
                            "white_space": "preserve",
                            "pattern": r"^(?:(((20(([02468][048])|([13579][26]))-02-29))|(20[0-9][0-9])-((((0[1-9])|(1[0-2]))-((0[1-9])|(1\d)|(2[0-8])))|((((0[13578])|(1[02]))-31)|(((0[1,3-9])|(1[0-2]))-(29|30))))))$",
                        }
                    )
                    tp_via_transp: DItpViaTransp = field(
                        metadata={
                            "name": "tpViaTransp",
                            "type": "Element",
                            "namespace": "http://www.portalfiscal.inf.br/nfe",
                            "white_space": "preserve",
                        }
                    )
                    v_afrmm: str | None = field(
                        default=None,
                        metadata={
                            "name": "vAFRMM",
                            "type": "Element",
                            "namespace": "http://www.portalfiscal.inf.br/nfe",
                            "white_space": "preserve",
                            "pattern": r"^(?:0|0\.[0-9]{2}|[1-9]{1}[0-9]{0,12}(\.[0-9]{2})?)$",
                        },
                    )
                    tp_intermedio: DItpIntermedio = field(
                        metadata={
                            "name": "tpIntermedio",
                            "type": "Element",
                            "namespace": "http://www.portalfiscal.inf.br/nfe",
                            "white_space": "preserve",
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
                            "pattern": r"^(?:[0-9A-Z]{12}[0-9]{2})$",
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
                    ufterceiro: TUfEmi | None = field(
                        default=None,
                        metadata={
                            "name": "UFTerceiro",
                            "type": "Element",
                            "namespace": "http://www.portalfiscal.inf.br/nfe",
                        },
                    )
                    c_exportador: str = field(
                        metadata={
                            "name": "cExportador",
                            "type": "Element",
                            "namespace": "http://www.portalfiscal.inf.br/nfe",
                            "min_length": 1,
                            "max_length": 60,
                            "white_space": "preserve",
                            "pattern": r"^(?:[!-ÿ]{1}[ -ÿ]{0,}[!-ÿ]{1}|[!-ÿ]{1})$",
                        }
                    )
                    adi: list[TNFe.InfNFe.Det.Prod.DI.Adi] = field(
                        default_factory=list,
                        metadata={
                            "type": "Element",
                            "namespace": "http://www.portalfiscal.inf.br/nfe",
                            "min_occurs": 1,
                            "max_occurs": 999,
                        },
                    )

                    @dataclass(kw_only=True)
                    class Adi:
                        """
                        :ivar n_adicao: Número da Adição
                        :ivar n_seq_adic: Número seqüencial do item
                        :ivar c_fabricante: Código do fabricante
                            estrangeiro (usado nos sistemas internos de
                            informação do emitente da NF-e)
                        :ivar v_desc_di: Valor do desconto do item
                        :ivar n_draw: Número do ato concessório de
                            Drawback
                        """

                        n_adicao: str | None = field(
                            default=None,
                            metadata={
                                "name": "nAdicao",
                                "type": "Element",
                                "namespace": "http://www.portalfiscal.inf.br/nfe",
                                "white_space": "preserve",
                                "pattern": r"^(?:[1-9]{1}[0-9]{0,2})$",
                            },
                        )
                        n_seq_adic: str = field(
                            metadata={
                                "name": "nSeqAdic",
                                "type": "Element",
                                "namespace": "http://www.portalfiscal.inf.br/nfe",
                                "white_space": "preserve",
                                "pattern": r"^(?:[1-9]{1}[0-9]{0,4})$",
                            }
                        )
                        c_fabricante: str = field(
                            metadata={
                                "name": "cFabricante",
                                "type": "Element",
                                "namespace": "http://www.portalfiscal.inf.br/nfe",
                                "min_length": 1,
                                "max_length": 60,
                                "white_space": "preserve",
                                "pattern": r"^(?:[!-ÿ]{1}[ -ÿ]{0,}[!-ÿ]{1}|[!-ÿ]{1})$",
                            }
                        )
                        v_desc_di: str | None = field(
                            default=None,
                            metadata={
                                "name": "vDescDI",
                                "type": "Element",
                                "namespace": "http://www.portalfiscal.inf.br/nfe",
                                "white_space": "preserve",
                                "pattern": r"^(?:0\.[0-9]{1}[1-9]{1}|0\.[1-9]{1}[0-9]{1}|[1-9]{1}[0-9]{0,12}(\.[0-9]{2})?)$",
                            },
                        )
                        n_draw: str | None = field(
                            default=None,
                            metadata={
                                "name": "nDraw",
                                "type": "Element",
                                "namespace": "http://www.portalfiscal.inf.br/nfe",
                                "min_length": 1,
                                "max_length": 20,
                                "white_space": "preserve",
                                "pattern": r"^(?:[!-ÿ]{1}[ -ÿ]{0,}[!-ÿ]{1}|[!-ÿ]{1})$",
                            },
                        )

                @dataclass(kw_only=True)
                class DetExport:
                    """
                    :ivar n_draw: Número do ato concessório de Drawback
                    :ivar export_ind: Exportação indireta
                    """

                    n_draw: str | None = field(
                        default=None,
                        metadata={
                            "name": "nDraw",
                            "type": "Element",
                            "namespace": "http://www.portalfiscal.inf.br/nfe",
                            "min_length": 1,
                            "max_length": 20,
                            "white_space": "preserve",
                            "pattern": r"^(?:[!-ÿ]{1}[ -ÿ]{0,}[!-ÿ]{1}|[!-ÿ]{1})$",
                        },
                    )
                    export_ind: (
                        TNFe.InfNFe.Det.Prod.DetExport.ExportInd | None
                    ) = field(
                        default=None,
                        metadata={
                            "name": "exportInd",
                            "type": "Element",
                            "namespace": "http://www.portalfiscal.inf.br/nfe",
                        },
                    )

                    @dataclass(kw_only=True)
                    class ExportInd:
                        """
                        :ivar n_re: Registro de exportação
                        :ivar ch_nfe: Chave de acesso da NF-e recebida
                            para exportação
                        :ivar q_export: Quantidade do item efetivamente
                            exportado
                        """

                        n_re: str = field(
                            metadata={
                                "name": "nRE",
                                "type": "Element",
                                "namespace": "http://www.portalfiscal.inf.br/nfe",
                                "white_space": "preserve",
                                "pattern": r"^(?:[0-9]{0,12})$",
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
                        q_export: str = field(
                            metadata={
                                "name": "qExport",
                                "type": "Element",
                                "namespace": "http://www.portalfiscal.inf.br/nfe",
                                "white_space": "preserve",
                                "pattern": r"^(?:0|0\.[0-9]{1,4}|[1-9]{1}[0-9]{0,10}|[1-9]{1}[0-9]{0,10}(\.[0-9]{1,4})?)$",
                            }
                        )

                @dataclass(kw_only=True)
                class Rastro:
                    """
                    :ivar n_lote: Número do lote do produto.
                    :ivar q_lote: Quantidade de produto no lote.
                    :ivar d_fab: Data de fabricação/produção. Formato
                        "AAAA-MM-DD".
                    :ivar d_val: Data de validade. Informar o último dia
                        do mês caso a validade não especifique o dia.
                        Formato "AAAA-MM-DD".
                    :ivar c_agreg:
                    """

                    n_lote: str = field(
                        metadata={
                            "name": "nLote",
                            "type": "Element",
                            "namespace": "http://www.portalfiscal.inf.br/nfe",
                            "min_length": 1,
                            "max_length": 20,
                            "white_space": "preserve",
                            "pattern": r"^(?:[!-ÿ]{1}[ -ÿ]{0,}[!-ÿ]{1}|[!-ÿ]{1})$",
                        }
                    )
                    q_lote: str = field(
                        metadata={
                            "name": "qLote",
                            "type": "Element",
                            "namespace": "http://www.portalfiscal.inf.br/nfe",
                            "white_space": "preserve",
                            "pattern": r"^(?:0|0\.[0-9]{3}|[1-9]{1}[0-9]{0,7}(\.[0-9]{1,3})?)$",
                        }
                    )
                    d_fab: str = field(
                        metadata={
                            "name": "dFab",
                            "type": "Element",
                            "namespace": "http://www.portalfiscal.inf.br/nfe",
                            "white_space": "preserve",
                            "pattern": r"^(?:(((20(([02468][048])|([13579][26]))-02-29))|(20[0-9][0-9])-((((0[1-9])|(1[0-2]))-((0[1-9])|(1\d)|(2[0-8])))|((((0[13578])|(1[02]))-31)|(((0[1,3-9])|(1[0-2]))-(29|30))))))$",
                        }
                    )
                    d_val: str = field(
                        metadata={
                            "name": "dVal",
                            "type": "Element",
                            "namespace": "http://www.portalfiscal.inf.br/nfe",
                            "white_space": "preserve",
                            "pattern": r"^(?:(((20(([02468][048])|([13579][26]))-02-29))|(20[0-9][0-9])-((((0[1-9])|(1[0-2]))-((0[1-9])|(1\d)|(2[0-8])))|((((0[13578])|(1[02]))-31)|(((0[1,3-9])|(1[0-2]))-(29|30))))))$",
                        }
                    )
                    c_agreg: str | None = field(
                        default=None,
                        metadata={
                            "name": "cAgreg",
                            "type": "Element",
                            "namespace": "http://www.portalfiscal.inf.br/nfe",
                            "min_length": 1,
                            "max_length": 20,
                            "white_space": "preserve",
                            "pattern": r"^(?:[!-ÿ]{1}[ -ÿ]{0,}[!-ÿ]{1}|[!-ÿ]{1})$",
                        },
                    )

                @dataclass(kw_only=True)
                class InfProdNFF:
                    """
                    :ivar c_prod_fisco: Código Fiscal do Produto
                    :ivar c_oper_nff: Código da operação selecionada na
                        NFF e relacionada ao item
                    """

                    c_prod_fisco: str = field(
                        metadata={
                            "name": "cProdFisco",
                            "type": "Element",
                            "namespace": "http://www.portalfiscal.inf.br/nfe",
                            "length": 14,
                            "white_space": "preserve",
                            "pattern": r"^(?:[!-ÿ]{1}[ -ÿ]{0,}[!-ÿ]{1}|[!-ÿ]{1})$",
                        }
                    )
                    c_oper_nff: str = field(
                        metadata={
                            "name": "cOperNFF",
                            "type": "Element",
                            "namespace": "http://www.portalfiscal.inf.br/nfe",
                            "white_space": "preserve",
                            "pattern": r"^(?:[0-9]{1,5})$",
                        }
                    )

                @dataclass(kw_only=True)
                class InfProdEmb:
                    """
                    :ivar x_emb: Embalagem do produto
                    :ivar q_vol_emb: Volume do produto na embalagem
                    :ivar u_emb: Unidade de Medida da Embalagem
                    """

                    x_emb: str = field(
                        metadata={
                            "name": "xEmb",
                            "type": "Element",
                            "namespace": "http://www.portalfiscal.inf.br/nfe",
                            "min_length": 1,
                            "max_length": 8,
                            "white_space": "preserve",
                            "pattern": r"^(?:[!-ÿ]{1}[ -ÿ]{0,}[!-ÿ]{1}|[!-ÿ]{1})$",
                        }
                    )
                    q_vol_emb: str = field(
                        metadata={
                            "name": "qVolEmb",
                            "type": "Element",
                            "namespace": "http://www.portalfiscal.inf.br/nfe",
                            "white_space": "preserve",
                            "pattern": r"^(?:0|0\.[0-9]{3}|[1-9]{1}[0-9]{0,7}(\.[0-9]{1,3})?)$",
                        }
                    )
                    u_emb: str = field(
                        metadata={
                            "name": "uEmb",
                            "type": "Element",
                            "namespace": "http://www.portalfiscal.inf.br/nfe",
                            "min_length": 1,
                            "max_length": 8,
                            "white_space": "preserve",
                            "pattern": r"^(?:[!-ÿ]{1}[ -ÿ]{0,}[!-ÿ]{1}|[!-ÿ]{1})$",
                        }
                    )

                @dataclass(kw_only=True)
                class VeicProd:
                    """
                    :ivar tp_op: Tipo da Operação (1 - Venda
                        concessionária; 2 - Faturamento direto; 3 -
                        Venda direta; 0 - Outros)
                    :ivar chassi: Chassi do veículo - VIN (código-
                        identificação-veículo)
                    :ivar c_cor: Cor do veículo (código de cada
                        montadora)
                    :ivar x_cor: Descrição da cor
                    :ivar pot: Potência máxima do motor do veículo em
                        cavalo vapor (CV). (potência-veículo)
                    :ivar cilin: Capacidade voluntária do motor expressa
                        em centímetros cúbicos (CC). (cilindradas)
                    :ivar peso_l: Peso líquido
                    :ivar peso_b: Peso bruto
                    :ivar n_serie: Serial (série)
                    :ivar tp_comb: Tipo de combustível-Tabela RENAVAM:
                        01-Álcool; 02-Gasolina; 03-Diesel;
                        16-Álcool/Gas.; 17-Gas./Álcool/GNV;
                        18-Gasolina/Elétrico
                    :ivar n_motor: Número do motor
                    :ivar cmt: CMT-Capacidade Máxima de Tração - em
                        Toneladas 4 casas decimais
                    :ivar dist: Distância entre eixos
                    :ivar ano_mod: Ano Modelo de Fabricação
                    :ivar ano_fab: Ano de Fabricação
                    :ivar tp_pint: Tipo de pintura
                    :ivar tp_veic: Tipo de veículo (utilizar tabela
                        RENAVAM)
                    :ivar esp_veic: Espécie de veículo (utilizar tabela
                        RENAVAM)
                    :ivar vin: Informa-se o veículo tem VIN (chassi)
                        remarcado. R-Remarcado N-NormalVIN
                    :ivar cond_veic: Condição do veículo (1 - acabado; 2
                        - inacabado; 3 - semi-acabado)
                    :ivar c_mod: Código Marca Modelo (utilizar tabela
                        RENAVAM)
                    :ivar c_cor_denatran: Código da Cor Segundo as
                        regras de pré-cadastro do DENATRAN:
                        01-AMARELO;02-AZUL;03-BEGE;04-BRANCA;05-CINZA;06-DOURADA;07-GRENA
                        08-LARANJA;09-MARROM;10-PRATA;11-PRETA;12-ROSA;13-ROXA;14-VERDE;15-VERMELHA;16-FANTASIA
                    :ivar lota: Quantidade máxima de permitida de
                        passageiros sentados, inclusive motorista.
                    :ivar tp_rest: Restrição 0 - Não há; 1 - Alienação
                        Fiduciária; 2 - Arrendamento Mercantil; 3 -
                        Reserva de Domínio; 4 - Penhor de Veículos; 9 -
                        outras.
                    """

                    tp_op: VeicProdtpOp = field(
                        metadata={
                            "name": "tpOp",
                            "type": "Element",
                            "namespace": "http://www.portalfiscal.inf.br/nfe",
                            "white_space": "preserve",
                        }
                    )
                    chassi: str = field(
                        metadata={
                            "type": "Element",
                            "namespace": "http://www.portalfiscal.inf.br/nfe",
                            "length": 17,
                            "white_space": "preserve",
                            "pattern": r"^(?:[A-Z0-9]+)$",
                        }
                    )
                    c_cor: str = field(
                        metadata={
                            "name": "cCor",
                            "type": "Element",
                            "namespace": "http://www.portalfiscal.inf.br/nfe",
                            "min_length": 1,
                            "max_length": 4,
                            "white_space": "preserve",
                            "pattern": r"^(?:[!-ÿ]{1}[ -ÿ]{0,}[!-ÿ]{1}|[!-ÿ]{1})$",
                        }
                    )
                    x_cor: str = field(
                        metadata={
                            "name": "xCor",
                            "type": "Element",
                            "namespace": "http://www.portalfiscal.inf.br/nfe",
                            "min_length": 1,
                            "max_length": 40,
                            "white_space": "preserve",
                            "pattern": r"^(?:[!-ÿ]{1}[ -ÿ]{0,}[!-ÿ]{1}|[!-ÿ]{1})$",
                        }
                    )
                    pot: str = field(
                        metadata={
                            "type": "Element",
                            "namespace": "http://www.portalfiscal.inf.br/nfe",
                            "min_length": 1,
                            "max_length": 4,
                            "white_space": "preserve",
                            "pattern": r"^(?:[!-ÿ]{1}[ -ÿ]{0,}[!-ÿ]{1}|[!-ÿ]{1})$",
                        }
                    )
                    cilin: str = field(
                        metadata={
                            "type": "Element",
                            "namespace": "http://www.portalfiscal.inf.br/nfe",
                            "min_length": 1,
                            "max_length": 4,
                            "white_space": "preserve",
                            "pattern": r"^(?:[!-ÿ]{1}[ -ÿ]{0,}[!-ÿ]{1}|[!-ÿ]{1})$",
                        }
                    )
                    peso_l: str = field(
                        metadata={
                            "name": "pesoL",
                            "type": "Element",
                            "namespace": "http://www.portalfiscal.inf.br/nfe",
                            "min_length": 1,
                            "max_length": 9,
                            "white_space": "preserve",
                            "pattern": r"^(?:[!-ÿ]{1}[ -ÿ]{0,}[!-ÿ]{1}|[!-ÿ]{1})$",
                        }
                    )
                    peso_b: str = field(
                        metadata={
                            "name": "pesoB",
                            "type": "Element",
                            "namespace": "http://www.portalfiscal.inf.br/nfe",
                            "min_length": 1,
                            "max_length": 9,
                            "white_space": "preserve",
                            "pattern": r"^(?:[!-ÿ]{1}[ -ÿ]{0,}[!-ÿ]{1}|[!-ÿ]{1})$",
                        }
                    )
                    n_serie: str = field(
                        metadata={
                            "name": "nSerie",
                            "type": "Element",
                            "namespace": "http://www.portalfiscal.inf.br/nfe",
                            "min_length": 1,
                            "max_length": 9,
                            "white_space": "preserve",
                            "pattern": r"^(?:[!-ÿ]{1}[ -ÿ]{0,}[!-ÿ]{1}|[!-ÿ]{1})$",
                        }
                    )
                    tp_comb: str = field(
                        metadata={
                            "name": "tpComb",
                            "type": "Element",
                            "namespace": "http://www.portalfiscal.inf.br/nfe",
                            "min_length": 1,
                            "max_length": 2,
                            "white_space": "preserve",
                            "pattern": r"^(?:[!-ÿ]{1}[ -ÿ]{0,}[!-ÿ]{1}|[!-ÿ]{1})$",
                        }
                    )
                    n_motor: str = field(
                        metadata={
                            "name": "nMotor",
                            "type": "Element",
                            "namespace": "http://www.portalfiscal.inf.br/nfe",
                            "min_length": 1,
                            "max_length": 21,
                            "white_space": "preserve",
                            "pattern": r"^(?:[!-ÿ]{1}[ -ÿ]{0,}[!-ÿ]{1}|[!-ÿ]{1})$",
                        }
                    )
                    cmt: str = field(
                        metadata={
                            "name": "CMT",
                            "type": "Element",
                            "namespace": "http://www.portalfiscal.inf.br/nfe",
                            "min_length": 1,
                            "max_length": 9,
                            "white_space": "preserve",
                            "pattern": r"^(?:[!-ÿ]{1}[ -ÿ]{0,}[!-ÿ]{1}|[!-ÿ]{1})$",
                        }
                    )
                    dist: str = field(
                        metadata={
                            "type": "Element",
                            "namespace": "http://www.portalfiscal.inf.br/nfe",
                            "min_length": 1,
                            "max_length": 4,
                            "white_space": "preserve",
                            "pattern": r"^(?:[!-ÿ]{1}[ -ÿ]{0,}[!-ÿ]{1}|[!-ÿ]{1})$",
                        }
                    )
                    ano_mod: str = field(
                        metadata={
                            "name": "anoMod",
                            "type": "Element",
                            "namespace": "http://www.portalfiscal.inf.br/nfe",
                            "white_space": "preserve",
                            "pattern": r"^(?:[0-9]{4})$",
                        }
                    )
                    ano_fab: str = field(
                        metadata={
                            "name": "anoFab",
                            "type": "Element",
                            "namespace": "http://www.portalfiscal.inf.br/nfe",
                            "white_space": "preserve",
                            "pattern": r"^(?:[0-9]{4})$",
                        }
                    )
                    tp_pint: str = field(
                        metadata={
                            "name": "tpPint",
                            "type": "Element",
                            "namespace": "http://www.portalfiscal.inf.br/nfe",
                            "length": 1,
                            "white_space": "preserve",
                            "pattern": r"^(?:[!-ÿ]{1}[ -ÿ]{0,}[!-ÿ]{1}|[!-ÿ]{1})$",
                        }
                    )
                    tp_veic: str = field(
                        metadata={
                            "name": "tpVeic",
                            "type": "Element",
                            "namespace": "http://www.portalfiscal.inf.br/nfe",
                            "white_space": "preserve",
                            "pattern": r"^(?:[0-9]{1,2})$",
                        }
                    )
                    esp_veic: str = field(
                        metadata={
                            "name": "espVeic",
                            "type": "Element",
                            "namespace": "http://www.portalfiscal.inf.br/nfe",
                            "white_space": "preserve",
                            "pattern": r"^(?:[0-9]{1})$",
                        }
                    )
                    vin: VeicProdVIN = field(
                        metadata={
                            "name": "VIN",
                            "type": "Element",
                            "namespace": "http://www.portalfiscal.inf.br/nfe",
                            "length": 1,
                        }
                    )
                    cond_veic: VeicProdcondVeic = field(
                        metadata={
                            "name": "condVeic",
                            "type": "Element",
                            "namespace": "http://www.portalfiscal.inf.br/nfe",
                            "white_space": "preserve",
                        }
                    )
                    c_mod: str = field(
                        metadata={
                            "name": "cMod",
                            "type": "Element",
                            "namespace": "http://www.portalfiscal.inf.br/nfe",
                            "white_space": "preserve",
                            "pattern": r"^(?:[0-9]{1,6})$",
                        }
                    )
                    c_cor_denatran: str = field(
                        metadata={
                            "name": "cCorDENATRAN",
                            "type": "Element",
                            "namespace": "http://www.portalfiscal.inf.br/nfe",
                            "min_length": 1,
                            "max_length": 2,
                            "white_space": "preserve",
                            "pattern": r"^(?:[0-9]{1,2})$",
                        }
                    )
                    lota: str = field(
                        metadata={
                            "type": "Element",
                            "namespace": "http://www.portalfiscal.inf.br/nfe",
                            "min_length": 1,
                            "max_length": 3,
                            "white_space": "preserve",
                            "pattern": r"^(?:[0-9]{1,3})$",
                        }
                    )
                    tp_rest: VeicProdtpRest = field(
                        metadata={
                            "name": "tpRest",
                            "type": "Element",
                            "namespace": "http://www.portalfiscal.inf.br/nfe",
                            "white_space": "preserve",
                        }
                    )

                @dataclass(kw_only=True)
                class Med:
                    """
                    :ivar c_prod_anvisa: Utilizar o número do registro
                        ANVISA  ou preencher com o literal “ISENTO”, no
                        caso de medicamento isento de registro na
                        ANVISA.
                    :ivar x_motivo_isencao: Obs.: Para medicamento
                        isento de registro na ANVISA, informar o número
                        da decisão que o isenta, como por exemplo o
                        número da Resolução da Diretoria Colegiada da
                        ANVISA (RDC).
                    :ivar v_pmc: Preço Máximo ao Consumidor.
                    """

                    c_prod_anvisa: str = field(
                        metadata={
                            "name": "cProdANVISA",
                            "type": "Element",
                            "namespace": "http://www.portalfiscal.inf.br/nfe",
                            "white_space": "preserve",
                            "pattern": r"^(?:[0-9]{11}|[0-9]{13}|ISENTO)$",
                        }
                    )
                    x_motivo_isencao: str | None = field(
                        default=None,
                        metadata={
                            "name": "xMotivoIsencao",
                            "type": "Element",
                            "namespace": "http://www.portalfiscal.inf.br/nfe",
                            "min_length": 1,
                            "max_length": 255,
                            "white_space": "preserve",
                            "pattern": r"^(?:[!-ÿ]{1}[ -ÿ]{0,}[!-ÿ]{1}|[!-ÿ]{1})$",
                        },
                    )
                    v_pmc: str = field(
                        metadata={
                            "name": "vPMC",
                            "type": "Element",
                            "namespace": "http://www.portalfiscal.inf.br/nfe",
                            "white_space": "preserve",
                            "pattern": r"^(?:0|0\.[0-9]{2}|[1-9]{1}[0-9]{0,12}(\.[0-9]{2})?)$",
                        }
                    )

                @dataclass(kw_only=True)
                class Arma:
                    """
                    :ivar tp_arma: Indicador do tipo de arma de fogo (0
                        - Uso permitido; 1 - Uso restrito)
                    :ivar n_serie: Número de série da arma
                    :ivar n_cano: Número de série do cano
                    :ivar descr: Descrição completa da arma,
                        compreendendo: calibre, marca, capacidade, tipo
                        de funcionamento, comprimento e demais elementos
                        que permitam a sua perfeita identificação.
                    """

                    tp_arma: ArmatpArma = field(
                        metadata={
                            "name": "tpArma",
                            "type": "Element",
                            "namespace": "http://www.portalfiscal.inf.br/nfe",
                            "white_space": "preserve",
                        }
                    )
                    n_serie: str = field(
                        metadata={
                            "name": "nSerie",
                            "type": "Element",
                            "namespace": "http://www.portalfiscal.inf.br/nfe",
                            "min_length": 1,
                            "max_length": 15,
                            "white_space": "preserve",
                            "pattern": r"^(?:[!-ÿ]{1}[ -ÿ]{0,}[!-ÿ]{1}|[!-ÿ]{1})$",
                        }
                    )
                    n_cano: str = field(
                        metadata={
                            "name": "nCano",
                            "type": "Element",
                            "namespace": "http://www.portalfiscal.inf.br/nfe",
                            "min_length": 1,
                            "max_length": 15,
                            "white_space": "preserve",
                            "pattern": r"^(?:[!-ÿ]{1}[ -ÿ]{0,}[!-ÿ]{1}|[!-ÿ]{1})$",
                        }
                    )
                    descr: str = field(
                        metadata={
                            "type": "Element",
                            "namespace": "http://www.portalfiscal.inf.br/nfe",
                            "min_length": 1,
                            "max_length": 256,
                            "white_space": "preserve",
                            "pattern": r"^(?:[!-ÿ]{1}[ -ÿ]{0,}[!-ÿ]{1}|[!-ÿ]{1})$",
                        }
                    )

                @dataclass(kw_only=True)
                class Comb:
                    """
                    :ivar c_prod_anp: Código de produto da ANP.
                        codificação de produtos do SIMP
                        (http://www.anp.gov.br)
                    :ivar desc_anp: Descrição do Produto conforme ANP.
                        Utilizar a descrição de produtos do Sistema de
                        Informações de Movimentação de Produtos - SIMP
                        (http://www.anp.gov.br/simp/).
                    :ivar p_glp: Percentual do GLP derivado do petróleo
                        no produto GLP (cProdANP=210203001). Informar em
                        número decimal o percentual do GLP derivado de
                        petróleo no produto GLP. Valores 0 a 100.
                    :ivar p_gnn: Percentual de gás natural nacional -
                        GLGNn para o produto GLP (cProdANP=210203001).
                        Informar em número decimal o percentual do Gás
                        Natural Nacional - GLGNn para o produto GLP.
                        Valores de 0 a 100.
                    :ivar p_gni: Percentual de gás natural importado
                        GLGNi para o produto GLP (cProdANP=210203001).
                        Informar em número deciaml o percentual do Gás
                        Natural Importado - GLGNi para o produto GLP.
                        Valores de 0 a 100.
                    :ivar v_part: Valor de partida (cProdANP=210203001).
                        Deve ser informado neste campo o valor por
                        quilograma sem ICMS.
                    :ivar codif: Código de autorização / registro do
                        CODIF. Informar apenas quando a UF utilizar o
                        CODIF (Sistema de Controle do
                        Diferimento do Imposto nas Operações com AEAC -
                        Álcool Etílico Anidro Combustível).
                    :ivar q_temp: Quantidade de combustível faturada à
                        temperatura ambiente. Informar quando a
                        quantidade faturada informada no campo qCom
                        (I10) tiver sido ajustada para uma temperatura
                        diferente da ambiente.
                    :ivar ufcons: Sigla da UF de Consumo
                    :ivar cide: CIDE Combustíveis
                    :ivar encerrante: Informações do grupo de
                        "encerrante"
                    :ivar p_bio: Percentual do índice de mistura do
                        Biodiesel (B100) no Óleo Diesel B instituído
                        pelo órgão regulamentador
                    :ivar orig_comb: Grupo indicador da origem do
                        combustível
                    """

                    c_prod_anp: str = field(
                        metadata={
                            "name": "cProdANP",
                            "type": "Element",
                            "namespace": "http://www.portalfiscal.inf.br/nfe",
                            "white_space": "preserve",
                            "pattern": r"^(?:[0-9]{9})$",
                        }
                    )
                    desc_anp: str = field(
                        metadata={
                            "name": "descANP",
                            "type": "Element",
                            "namespace": "http://www.portalfiscal.inf.br/nfe",
                            "min_length": 2,
                            "max_length": 95,
                            "white_space": "preserve",
                            "pattern": r"^(?:[!-ÿ]{1}[ -ÿ]{0,}[!-ÿ]{1}|[!-ÿ]{1})$",
                        }
                    )
                    p_glp: str | None = field(
                        default=None,
                        metadata={
                            "name": "pGLP",
                            "type": "Element",
                            "namespace": "http://www.portalfiscal.inf.br/nfe",
                            "white_space": "preserve",
                            "pattern": r"^(?:0(\.[0-9]{2,4})?|[1-9]{1}[0-9]{0,1}(\.[0-9]{2,4})?|100(\.0{2,4})?)$",
                        },
                    )
                    p_gnn: str | None = field(
                        default=None,
                        metadata={
                            "name": "pGNn",
                            "type": "Element",
                            "namespace": "http://www.portalfiscal.inf.br/nfe",
                            "white_space": "preserve",
                            "pattern": r"^(?:0(\.[0-9]{2,4})?|[1-9]{1}[0-9]{0,1}(\.[0-9]{2,4})?|100(\.0{2,4})?)$",
                        },
                    )
                    p_gni: str | None = field(
                        default=None,
                        metadata={
                            "name": "pGNi",
                            "type": "Element",
                            "namespace": "http://www.portalfiscal.inf.br/nfe",
                            "white_space": "preserve",
                            "pattern": r"^(?:0(\.[0-9]{2,4})?|[1-9]{1}[0-9]{0,1}(\.[0-9]{2,4})?|100(\.0{2,4})?)$",
                        },
                    )
                    v_part: str | None = field(
                        default=None,
                        metadata={
                            "name": "vPart",
                            "type": "Element",
                            "namespace": "http://www.portalfiscal.inf.br/nfe",
                            "white_space": "preserve",
                            "pattern": r"^(?:0|0\.[0-9]{2}|[1-9]{1}[0-9]{0,12}(\.[0-9]{2})?)$",
                        },
                    )
                    codif: str | None = field(
                        default=None,
                        metadata={
                            "name": "CODIF",
                            "type": "Element",
                            "namespace": "http://www.portalfiscal.inf.br/nfe",
                            "white_space": "preserve",
                            "pattern": r"^(?:[0-9]{1,21})$",
                        },
                    )
                    q_temp: str | None = field(
                        default=None,
                        metadata={
                            "name": "qTemp",
                            "type": "Element",
                            "namespace": "http://www.portalfiscal.inf.br/nfe",
                            "white_space": "preserve",
                            "pattern": r"^(?:0\.[1-9]{1}[0-9]{3}|0\.[0-9]{3}[1-9]{1}|0\.[0-9]{2}[1-9]{1}[0-9]{1}|0\.[0-9]{1}[1-9]{1}[0-9]{2}|[1-9]{1}[0-9]{0,11}(\.[0-9]{4})?)$",
                        },
                    )
                    ufcons: TUf = field(
                        metadata={
                            "name": "UFCons",
                            "type": "Element",
                            "namespace": "http://www.portalfiscal.inf.br/nfe",
                        }
                    )
                    cide: TNFe.InfNFe.Det.Prod.Comb.CIDE | None = field(
                        default=None,
                        metadata={
                            "name": "CIDE",
                            "type": "Element",
                            "namespace": "http://www.portalfiscal.inf.br/nfe",
                        },
                    )
                    encerrante: TNFe.InfNFe.Det.Prod.Comb.Encerrante | None = (
                        field(
                            default=None,
                            metadata={
                                "type": "Element",
                                "namespace": "http://www.portalfiscal.inf.br/nfe",
                            },
                        )
                    )
                    p_bio: str | None = field(
                        default=None,
                        metadata={
                            "name": "pBio",
                            "type": "Element",
                            "namespace": "http://www.portalfiscal.inf.br/nfe",
                            "white_space": "preserve",
                            "pattern": r"^(?:0(\.[1-9][0-9]{0,3})|0(\.[0][1-9][0-9]{0,2})|0(\.[0][0][1-9][0-9]{0,1})|0(\.[0][0][0][1-9])|100(\.[0]{1,4})?|[1-9]{1}[0-9]{0,1}(\.[0-9]{1,4})?)$",
                        },
                    )
                    orig_comb: list[TNFe.InfNFe.Det.Prod.Comb.OrigComb] = (
                        field(
                            default_factory=list,
                            metadata={
                                "name": "origComb",
                                "type": "Element",
                                "namespace": "http://www.portalfiscal.inf.br/nfe",
                                "max_occurs": 30,
                            },
                        )
                    )

                    @dataclass(kw_only=True)
                    class CIDE:
                        """
                        :ivar q_bcprod: BC do CIDE ( Quantidade
                            comercializada)
                        :ivar v_aliq_prod: Alíquota do CIDE  (em reais)
                        :ivar v_cide: Valor do CIDE
                        """

                        q_bcprod: str = field(
                            metadata={
                                "name": "qBCProd",
                                "type": "Element",
                                "namespace": "http://www.portalfiscal.inf.br/nfe",
                                "white_space": "preserve",
                                "pattern": r"^(?:0|0\.[0-9]{1,4}|[1-9]{1}[0-9]{0,11}|[1-9]{1}[0-9]{0,11}(\.[0-9]{1,4})?)$",
                            }
                        )
                        v_aliq_prod: str = field(
                            metadata={
                                "name": "vAliqProd",
                                "type": "Element",
                                "namespace": "http://www.portalfiscal.inf.br/nfe",
                                "white_space": "preserve",
                                "pattern": r"^(?:0|0\.[0-9]{4}|[1-9]{1}[0-9]{0,10}(\.[0-9]{4})?)$",
                            }
                        )
                        v_cide: str = field(
                            metadata={
                                "name": "vCIDE",
                                "type": "Element",
                                "namespace": "http://www.portalfiscal.inf.br/nfe",
                                "white_space": "preserve",
                                "pattern": r"^(?:0|0\.[0-9]{2}|[1-9]{1}[0-9]{0,12}(\.[0-9]{2})?)$",
                            }
                        )

                    @dataclass(kw_only=True)
                    class Encerrante:
                        """
                        :ivar n_bico: Numero de identificação do Bico
                            utilizado no abastecimento
                        :ivar n_bomba: Numero de identificação da bomba
                            ao qual o bico está interligado
                        :ivar n_tanque: Numero de identificação do
                            tanque ao qual o bico está interligado
                        :ivar v_enc_ini: Valor do Encerrante no ínicio
                            do abastecimento
                        :ivar v_enc_fin: Valor do Encerrante no final do
                            abastecimento
                        """

                        n_bico: str = field(
                            metadata={
                                "name": "nBico",
                                "type": "Element",
                                "namespace": "http://www.portalfiscal.inf.br/nfe",
                                "white_space": "preserve",
                                "pattern": r"^(?:[0-9]{1,3})$",
                            }
                        )
                        n_bomba: str | None = field(
                            default=None,
                            metadata={
                                "name": "nBomba",
                                "type": "Element",
                                "namespace": "http://www.portalfiscal.inf.br/nfe",
                                "white_space": "preserve",
                                "pattern": r"^(?:[0-9]{1,3})$",
                            },
                        )
                        n_tanque: str = field(
                            metadata={
                                "name": "nTanque",
                                "type": "Element",
                                "namespace": "http://www.portalfiscal.inf.br/nfe",
                                "white_space": "preserve",
                                "pattern": r"^(?:[0-9]{1,3})$",
                            }
                        )
                        v_enc_ini: str = field(
                            metadata={
                                "name": "vEncIni",
                                "type": "Element",
                                "namespace": "http://www.portalfiscal.inf.br/nfe",
                                "white_space": "preserve",
                                "pattern": r"^(?:0|0\.[0-9]{3}|[1-9]{1}[0-9]{0,11}(\.[0-9]{3})?)$",
                            }
                        )
                        v_enc_fin: str = field(
                            metadata={
                                "name": "vEncFin",
                                "type": "Element",
                                "namespace": "http://www.portalfiscal.inf.br/nfe",
                                "white_space": "preserve",
                                "pattern": r"^(?:0|0\.[0-9]{3}|[1-9]{1}[0-9]{0,11}(\.[0-9]{3})?)$",
                            }
                        )

                    @dataclass(kw_only=True)
                    class OrigComb:
                        """
                        :ivar ind_import: Indicador de importação
                            0=Nacional; 1=Importado;
                        :ivar c_uforig: UF de origem do produtor ou do
                            importado
                        :ivar p_orig: Percentual originário para a UF
                        """

                        ind_import: OrigCombindImport = field(
                            metadata={
                                "name": "indImport",
                                "type": "Element",
                                "namespace": "http://www.portalfiscal.inf.br/nfe",
                                "white_space": "preserve",
                            }
                        )
                        c_uforig: TCodUfIBGE = field(
                            metadata={
                                "name": "cUFOrig",
                                "type": "Element",
                                "namespace": "http://www.portalfiscal.inf.br/nfe",
                            }
                        )
                        p_orig: str = field(
                            metadata={
                                "name": "pOrig",
                                "type": "Element",
                                "namespace": "http://www.portalfiscal.inf.br/nfe",
                                "white_space": "preserve",
                                "pattern": r"^(?:0(\.[1-9][0-9]{0,3})|0(\.[0][1-9][0-9]{0,2})|0(\.[0][0][1-9][0-9]{0,1})|0(\.[0][0][0][1-9])|100(\.[0]{1,4})?|[1-9]{1}[0-9]{0,1}(\.[0-9]{1,4})?)$",
                            }
                        )

            @dataclass(kw_only=True)
            class Imposto:
                """
                :ivar v_tot_trib: Valor estimado total de impostos
                    federais, estaduais e municipais
                :ivar icms: Dados do ICMS Normal e ST
                :ivar ipi:
                :ivar ii: Dados do Imposto de Importação
                :ivar issqn: ISSQN
                :ivar pis: Dados do PIS
                :ivar pisst: Dados do PIS Substituição Tributária
                :ivar cofins: Dados do COFINS
                :ivar cofinsst: Dados do COFINS da Substituição
                    Tributaria;
                :ivar icmsufdest: Grupo a ser informado nas vendas
                    interestarduais para consumidor final, não
                    contribuinte de ICMS
                :ivar is_value: Grupo de informações do Imposto Seletivo
                :ivar ibscbs: Grupo de informações dos tributos IBS, CBS
                    e Imposto Seletivo
                """

                v_tot_trib: str | None = field(
                    default=None,
                    metadata={
                        "name": "vTotTrib",
                        "type": "Element",
                        "namespace": "http://www.portalfiscal.inf.br/nfe",
                        "white_space": "preserve",
                        "pattern": r"^(?:0|0\.[0-9]{2}|[1-9]{1}[0-9]{0,12}(\.[0-9]{2})?)$",
                    },
                )
                icms: TNFe.InfNFe.Det.Imposto.ICMS | None = field(
                    default=None,
                    metadata={
                        "name": "ICMS",
                        "type": "Element",
                        "namespace": "http://www.portalfiscal.inf.br/nfe",
                    },
                )
                ipi: TIpi | None = field(
                    default=None,
                    metadata={
                        "name": "IPI",
                        "type": "Element",
                        "namespace": "http://www.portalfiscal.inf.br/nfe",
                    },
                )
                ii: TNFe.InfNFe.Det.Imposto.II | None = field(
                    default=None,
                    metadata={
                        "name": "II",
                        "type": "Element",
                        "namespace": "http://www.portalfiscal.inf.br/nfe",
                    },
                )
                issqn: TNFe.InfNFe.Det.Imposto.ISSQN | None = field(
                    default=None,
                    metadata={
                        "name": "ISSQN",
                        "type": "Element",
                        "namespace": "http://www.portalfiscal.inf.br/nfe",
                    },
                )
                pis: TNFe.InfNFe.Det.Imposto.PIS | None = field(
                    default=None,
                    metadata={
                        "name": "PIS",
                        "type": "Element",
                        "namespace": "http://www.portalfiscal.inf.br/nfe",
                    },
                )
                pisst: TNFe.InfNFe.Det.Imposto.PISST | None = field(
                    default=None,
                    metadata={
                        "name": "PISST",
                        "type": "Element",
                        "namespace": "http://www.portalfiscal.inf.br/nfe",
                    },
                )
                cofins: TNFe.InfNFe.Det.Imposto.COFINS | None = field(
                    default=None,
                    metadata={
                        "name": "COFINS",
                        "type": "Element",
                        "namespace": "http://www.portalfiscal.inf.br/nfe",
                    },
                )
                cofinsst: TNFe.InfNFe.Det.Imposto.COFINSST | None = field(
                    default=None,
                    metadata={
                        "name": "COFINSST",
                        "type": "Element",
                        "namespace": "http://www.portalfiscal.inf.br/nfe",
                    },
                )
                icmsufdest: TNFe.InfNFe.Det.Imposto.ICMSUFDest | None = field(
                    default=None,
                    metadata={
                        "name": "ICMSUFDest",
                        "type": "Element",
                        "namespace": "http://www.portalfiscal.inf.br/nfe",
                    },
                )
                is_value: TIS | None = field(
                    default=None,
                    metadata={
                        "name": "IS",
                        "type": "Element",
                        "namespace": "http://www.portalfiscal.inf.br/nfe",
                    },
                )
                ibscbs: TTribNFe | None = field(
                    default=None,
                    metadata={
                        "name": "IBSCBS",
                        "type": "Element",
                        "namespace": "http://www.portalfiscal.inf.br/nfe",
                    },
                )

                @dataclass(kw_only=True)
                class PIS:
                    """
                    :ivar pisaliq: Código de Situação Tributária do PIS.
                        01 – Operação Tributável - Base de Cálculo =
                        Valor da Operação Alíquota Normal
                        (Cumulativo/Não Cumulativo); 02 - Operação
                        Tributável - Base de Calculo = Valor da Operação
                        (Alíquota Diferenciada);
                    :ivar pisqtde: Código de Situação Tributária do PIS.
                        03 - Operação Tributável - Base de Calculo =
                        Quantidade Vendida x Alíquota por Unidade de
                        Produto;
                    :ivar pisnt: Código de Situação Tributária do PIS.
                        04 - Operação Tributável - Tributação Monofásica
                        - (Alíquota Zero); 06 - Operação Tributável -
                        Alíquota Zero; 07 - Operação Isenta da
                        contribuição; 08 - Operação Sem Incidência da
                        contribuição; 09 - Operação com suspensão da
                        contribuição;
                    :ivar pisoutr: Código de Situação Tributária do PIS.
                        99 - Outras Operações.
                    """

                    pisaliq: TNFe.InfNFe.Det.Imposto.PIS.PISAliq | None = (
                        field(
                            default=None,
                            metadata={
                                "name": "PISAliq",
                                "type": "Element",
                                "namespace": "http://www.portalfiscal.inf.br/nfe",
                            },
                        )
                    )
                    pisqtde: TNFe.InfNFe.Det.Imposto.PIS.PISQtde | None = (
                        field(
                            default=None,
                            metadata={
                                "name": "PISQtde",
                                "type": "Element",
                                "namespace": "http://www.portalfiscal.inf.br/nfe",
                            },
                        )
                    )
                    pisnt: TNFe.InfNFe.Det.Imposto.PIS.PISNT | None = field(
                        default=None,
                        metadata={
                            "name": "PISNT",
                            "type": "Element",
                            "namespace": "http://www.portalfiscal.inf.br/nfe",
                        },
                    )
                    pisoutr: TNFe.InfNFe.Det.Imposto.PIS.PISOutr | None = (
                        field(
                            default=None,
                            metadata={
                                "name": "PISOutr",
                                "type": "Element",
                                "namespace": "http://www.portalfiscal.inf.br/nfe",
                            },
                        )
                    )

                    @dataclass(kw_only=True)
                    class PISAliq:
                        """
                        :ivar cst: Código de Situação Tributária do PIS.
                            01 – Operação Tributável - Base de Cálculo =
                            Valor da Operação Alíquota Normal
                            (Cumulativo/Não Cumulativo); 02 - Operação
                            Tributável - Base de Calculo = Valor da
                            Operação (Alíquota Diferenciada);
                        :ivar v_bc: Valor da BC do PIS
                        :ivar p_pis: Alíquota do PIS (em percentual)
                        :ivar v_pis: Valor do PIS
                        """

                        cst: PISAliqCST = field(
                            metadata={
                                "name": "CST",
                                "type": "Element",
                                "namespace": "http://www.portalfiscal.inf.br/nfe",
                                "white_space": "preserve",
                            }
                        )
                        v_bc: str = field(
                            metadata={
                                "name": "vBC",
                                "type": "Element",
                                "namespace": "http://www.portalfiscal.inf.br/nfe",
                                "white_space": "preserve",
                                "pattern": r"^(?:0|0\.[0-9]{2}|[1-9]{1}[0-9]{0,12}(\.[0-9]{2})?)$",
                            }
                        )
                        p_pis: str = field(
                            metadata={
                                "name": "pPIS",
                                "type": "Element",
                                "namespace": "http://www.portalfiscal.inf.br/nfe",
                                "white_space": "preserve",
                                "pattern": r"^(?:0|0\.[0-9]{2,4}|[1-9]{1}[0-9]{0,2}(\.[0-9]{2,4})?)$",
                            }
                        )
                        v_pis: str = field(
                            metadata={
                                "name": "vPIS",
                                "type": "Element",
                                "namespace": "http://www.portalfiscal.inf.br/nfe",
                                "white_space": "preserve",
                                "pattern": r"^(?:0|0\.[0-9]{2}|[1-9]{1}[0-9]{0,12}(\.[0-9]{2})?)$",
                            }
                        )

                    @dataclass(kw_only=True)
                    class PISQtde:
                        """
                        :ivar cst: Código de Situação Tributária do PIS.
                            03 - Operação Tributável - Base de Calculo =
                            Quantidade Vendida x Alíquota por Unidade de
                            Produto;
                        :ivar q_bcprod: Quantidade Vendida  (NT2011/004)
                        :ivar v_aliq_prod: Alíquota do PIS (em reais)
                            (NT2011/004)
                        :ivar v_pis: Valor do PIS
                        """

                        cst: PISQtdeCST = field(
                            metadata={
                                "name": "CST",
                                "type": "Element",
                                "namespace": "http://www.portalfiscal.inf.br/nfe",
                                "white_space": "preserve",
                            }
                        )
                        q_bcprod: str = field(
                            metadata={
                                "name": "qBCProd",
                                "type": "Element",
                                "namespace": "http://www.portalfiscal.inf.br/nfe",
                                "white_space": "preserve",
                                "pattern": r"^(?:0|0\.[0-9]{1,4}|[1-9]{1}[0-9]{0,11}|[1-9]{1}[0-9]{0,11}(\.[0-9]{1,4})?)$",
                            }
                        )
                        v_aliq_prod: str = field(
                            metadata={
                                "name": "vAliqProd",
                                "type": "Element",
                                "namespace": "http://www.portalfiscal.inf.br/nfe",
                                "white_space": "preserve",
                                "pattern": r"^(?:0|0\.[0-9]{1,4}|[1-9]{1}[0-9]{0,10}|[1-9]{1}[0-9]{0,10}(\.[0-9]{1,4})?)$",
                            }
                        )
                        v_pis: str = field(
                            metadata={
                                "name": "vPIS",
                                "type": "Element",
                                "namespace": "http://www.portalfiscal.inf.br/nfe",
                                "white_space": "preserve",
                                "pattern": r"^(?:0|0\.[0-9]{2}|[1-9]{1}[0-9]{0,12}(\.[0-9]{2})?)$",
                            }
                        )

                    @dataclass(kw_only=True)
                    class PISNT:
                        """
                        :ivar cst: Código de Situação Tributária do PIS.
                            04 - Operação Tributável - Tributação
                            Monofásica - (Alíquota Zero); 05 - Operação
                            Tributável (ST); 06 - Operação Tributável -
                            Alíquota Zero; 07 - Operação Isenta da
                            contribuição; 08 - Operação Sem Incidência
                            da contribuição; 09 - Operação com suspensão
                            da contribuição;
                        """

                        cst: PISNTCST = field(
                            metadata={
                                "name": "CST",
                                "type": "Element",
                                "namespace": "http://www.portalfiscal.inf.br/nfe",
                                "white_space": "preserve",
                            }
                        )

                    @dataclass(kw_only=True)
                    class PISOutr:
                        """
                        :ivar cst: Código de Situação Tributária do PIS.
                            99 - Outras Operações.
                        :ivar v_bc: Valor da BC do PIS
                        :ivar p_pis: Alíquota do PIS (em percentual)
                        :ivar q_bcprod: Quantidade Vendida (NT2011/004)
                        :ivar v_aliq_prod: Alíquota do PIS (em reais)
                            (NT2011/004)
                        :ivar v_pis: Valor do PIS
                        """

                        cst: PISOutrCST = field(
                            metadata={
                                "name": "CST",
                                "type": "Element",
                                "namespace": "http://www.portalfiscal.inf.br/nfe",
                                "white_space": "preserve",
                            }
                        )
                        v_bc: str | None = field(
                            default=None,
                            metadata={
                                "name": "vBC",
                                "type": "Element",
                                "namespace": "http://www.portalfiscal.inf.br/nfe",
                                "white_space": "preserve",
                                "pattern": r"^(?:0|0\.[0-9]{2}|[1-9]{1}[0-9]{0,12}(\.[0-9]{2})?)$",
                            },
                        )
                        p_pis: str | None = field(
                            default=None,
                            metadata={
                                "name": "pPIS",
                                "type": "Element",
                                "namespace": "http://www.portalfiscal.inf.br/nfe",
                                "white_space": "preserve",
                                "pattern": r"^(?:0|0\.[0-9]{2,4}|[1-9]{1}[0-9]{0,2}(\.[0-9]{2,4})?)$",
                            },
                        )
                        q_bcprod: str | None = field(
                            default=None,
                            metadata={
                                "name": "qBCProd",
                                "type": "Element",
                                "namespace": "http://www.portalfiscal.inf.br/nfe",
                                "white_space": "preserve",
                                "pattern": r"^(?:0|0\.[0-9]{1,4}|[1-9]{1}[0-9]{0,11}|[1-9]{1}[0-9]{0,11}(\.[0-9]{1,4})?)$",
                            },
                        )
                        v_aliq_prod: str | None = field(
                            default=None,
                            metadata={
                                "name": "vAliqProd",
                                "type": "Element",
                                "namespace": "http://www.portalfiscal.inf.br/nfe",
                                "white_space": "preserve",
                                "pattern": r"^(?:0|0\.[0-9]{1,4}|[1-9]{1}[0-9]{0,10}|[1-9]{1}[0-9]{0,10}(\.[0-9]{1,4})?)$",
                            },
                        )
                        v_pis: str = field(
                            metadata={
                                "name": "vPIS",
                                "type": "Element",
                                "namespace": "http://www.portalfiscal.inf.br/nfe",
                                "white_space": "preserve",
                                "pattern": r"^(?:0|0\.[0-9]{2}|[1-9]{1}[0-9]{0,12}(\.[0-9]{2})?)$",
                            }
                        )

                @dataclass(kw_only=True)
                class PISST:
                    """
                    :ivar v_bc: Valor da BC do PIS ST
                    :ivar p_pis: Alíquota do PIS ST (em percentual)
                    :ivar q_bcprod: Quantidade Vendida
                    :ivar v_aliq_prod: Alíquota do PIS ST (em reais)
                    :ivar v_pis: Valor do PIS ST
                    :ivar ind_soma_pisst: Indica se o valor do PISST
                        compõe o valor total da NF-e
                    """

                    v_bc: str | None = field(
                        default=None,
                        metadata={
                            "name": "vBC",
                            "type": "Element",
                            "namespace": "http://www.portalfiscal.inf.br/nfe",
                            "white_space": "preserve",
                            "pattern": r"^(?:0\.[0-9]{1}[1-9]{1}|0\.[1-9]{1}[0-9]{1}|[1-9]{1}[0-9]{0,12}(\.[0-9]{2})?)$",
                        },
                    )
                    p_pis: str | None = field(
                        default=None,
                        metadata={
                            "name": "pPIS",
                            "type": "Element",
                            "namespace": "http://www.portalfiscal.inf.br/nfe",
                            "white_space": "preserve",
                            "pattern": r"^(?:0|0\.[0-9]{2,4}|[1-9]{1}[0-9]{0,2}(\.[0-9]{2,4})?)$",
                        },
                    )
                    q_bcprod: str | None = field(
                        default=None,
                        metadata={
                            "name": "qBCProd",
                            "type": "Element",
                            "namespace": "http://www.portalfiscal.inf.br/nfe",
                            "white_space": "preserve",
                            "pattern": r"^(?:0|0\.[0-9]{1,4}|[1-9]{1}[0-9]{0,11}|[1-9]{1}[0-9]{0,11}(\.[0-9]{4})?)$",
                        },
                    )
                    v_aliq_prod: str | None = field(
                        default=None,
                        metadata={
                            "name": "vAliqProd",
                            "type": "Element",
                            "namespace": "http://www.portalfiscal.inf.br/nfe",
                            "white_space": "preserve",
                            "pattern": r"^(?:0|0\.[0-9]{4}|[1-9]{1}[0-9]{0,10}(\.[0-9]{4})?)$",
                        },
                    )
                    v_pis: str = field(
                        metadata={
                            "name": "vPIS",
                            "type": "Element",
                            "namespace": "http://www.portalfiscal.inf.br/nfe",
                            "white_space": "preserve",
                            "pattern": r"^(?:0|0\.[0-9]{2}|[1-9]{1}[0-9]{0,12}(\.[0-9]{2})?)$",
                        }
                    )
                    ind_soma_pisst: PISSTindSomaPISST | None = field(
                        default=None,
                        metadata={
                            "name": "indSomaPISST",
                            "type": "Element",
                            "namespace": "http://www.portalfiscal.inf.br/nfe",
                            "white_space": "preserve",
                        },
                    )

                @dataclass(kw_only=True)
                class COFINS:
                    """
                    :ivar cofinsaliq: Código de Situação Tributária do
                        COFINS. 01 – Operação Tributável - Base de
                        Cálculo = Valor da Operação Alíquota Normal
                        (Cumulativo/Não Cumulativo); 02 - Operação
                        Tributável - Base de Calculo = Valor da Operação
                        (Alíquota Diferenciada);
                    :ivar cofinsqtde: Código de Situação Tributária do
                        COFINS. 03 - Operação Tributável - Base de
                        Calculo = Quantidade Vendida x Alíquota por
                        Unidade de Produto;
                    :ivar cofinsnt: Código de Situação Tributária do
                        COFINS: 04 - Operação Tributável - Tributação
                        Monofásica - (Alíquota Zero); 06 - Operação
                        Tributável - Alíquota Zero; 07 - Operação Isenta
                        da contribuição; 08 - Operação Sem Incidência da
                        contribuição; 09 - Operação com suspensão da
                        contribuição;
                    :ivar cofinsoutr: Código de Situação Tributária do
                        COFINS: 49 - Outras Operações de Saída 50 -
                        Operação com Direito a Crédito - Vinculada
                        Exclusivamente a Receita Tributada no Mercado
                        Interno 51 - Operação com Direito a Crédito –
                        Vinculada Exclusivamente a Receita Não Tributada
                        no Mercado Interno 52 - Operação com Direito a
                        Crédito - Vinculada Exclusivamente a Receita de
                        Exportação 53 - Operação com Direito a Crédito -
                        Vinculada a Receitas Tributadas e Não-Tributadas
                        no Mercado Interno 54 - Operação com Direito a
                        Crédito - Vinculada a Receitas Tributadas no
                        Mercado Interno e de Exportação 55 - Operação
                        com Direito a Crédito - Vinculada a Receitas
                        Não-Tributadas no Mercado Interno e de
                        Exportação 56 - Operação com Direito a Crédito -
                        Vinculada a Receitas Tributadas e Não-Tributadas
                        no Mercado Interno, e de Exportação 60 - Crédito
                        Presumido - Operação de Aquisição Vinculada
                        Exclusivamente a Receita Tributada no Mercado
                        Interno 61 - Crédito Presumido - Operação de
                        Aquisição Vinculada Exclusivamente a Receita
                        Não-Tributada no Mercado Interno 62 - Crédito
                        Presumido - Operação de Aquisição Vinculada
                        Exclusivamente a Receita de Exportação 63 -
                        Crédito Presumido - Operação de Aquisição
                        Vinculada a Receitas Tributadas e Não-Tributadas
                        no Mercado Interno 64 - Crédito Presumido -
                        Operação de Aquisição Vinculada a Receitas
                        Tributadas no Mercado Interno e de Exportação 65
                        - Crédito Presumido - Operação de Aquisição
                        Vinculada a Receitas Não-Tributadas no Mercado
                        Interno e de Exportação 66 - Crédito Presumido -
                        Operação de Aquisição Vinculada a Receitas
                        Tributadas e Não-Tributadas no Mercado Interno,
                        e de Exportação 67 - Crédito Presumido - Outras
                        Operações 70 - Operação de Aquisição sem Direito
                        a Crédito 71 - Operação de Aquisição com Isenção
                        72 - Operação de Aquisição com Suspensão 73 -
                        Operação de Aquisição a Alíquota Zero 74 -
                        Operação de Aquisição sem Incidência da
                        Contribuição 75 - Operação de Aquisição por
                        Substituição Tributária 98 - Outras Operações de
                        Entrada 99 - Outras Operações.
                    """

                    cofinsaliq: (
                        TNFe.InfNFe.Det.Imposto.COFINS.COFINSAliq | None
                    ) = field(
                        default=None,
                        metadata={
                            "name": "COFINSAliq",
                            "type": "Element",
                            "namespace": "http://www.portalfiscal.inf.br/nfe",
                        },
                    )
                    cofinsqtde: (
                        TNFe.InfNFe.Det.Imposto.COFINS.COFINSQtde | None
                    ) = field(
                        default=None,
                        metadata={
                            "name": "COFINSQtde",
                            "type": "Element",
                            "namespace": "http://www.portalfiscal.inf.br/nfe",
                        },
                    )
                    cofinsnt: (
                        TNFe.InfNFe.Det.Imposto.COFINS.COFINSNT | None
                    ) = field(
                        default=None,
                        metadata={
                            "name": "COFINSNT",
                            "type": "Element",
                            "namespace": "http://www.portalfiscal.inf.br/nfe",
                        },
                    )
                    cofinsoutr: (
                        TNFe.InfNFe.Det.Imposto.COFINS.COFINSOutr | None
                    ) = field(
                        default=None,
                        metadata={
                            "name": "COFINSOutr",
                            "type": "Element",
                            "namespace": "http://www.portalfiscal.inf.br/nfe",
                        },
                    )

                    @dataclass(kw_only=True)
                    class COFINSAliq:
                        """
                        :ivar cst: Código de Situação Tributária do
                            COFINS. 01 – Operação Tributável - Base de
                            Cálculo = Valor da Operação Alíquota Normal
                            (Cumulativo/Não Cumulativo); 02 - Operação
                            Tributável - Base de Calculo = Valor da
                            Operação (Alíquota Diferenciada);
                        :ivar v_bc: Valor da BC do COFINS
                        :ivar p_cofins: Alíquota do COFINS (em
                            percentual)
                        :ivar v_cofins: Valor do COFINS
                        """

                        cst: COFINSAliqCST = field(
                            metadata={
                                "name": "CST",
                                "type": "Element",
                                "namespace": "http://www.portalfiscal.inf.br/nfe",
                                "white_space": "preserve",
                            }
                        )
                        v_bc: str = field(
                            metadata={
                                "name": "vBC",
                                "type": "Element",
                                "namespace": "http://www.portalfiscal.inf.br/nfe",
                                "white_space": "preserve",
                                "pattern": r"^(?:0|0\.[0-9]{2}|[1-9]{1}[0-9]{0,12}(\.[0-9]{2})?)$",
                            }
                        )
                        p_cofins: str = field(
                            metadata={
                                "name": "pCOFINS",
                                "type": "Element",
                                "namespace": "http://www.portalfiscal.inf.br/nfe",
                                "white_space": "preserve",
                                "pattern": r"^(?:0|0\.[0-9]{2,4}|[1-9]{1}[0-9]{0,2}(\.[0-9]{2,4})?)$",
                            }
                        )
                        v_cofins: str = field(
                            metadata={
                                "name": "vCOFINS",
                                "type": "Element",
                                "namespace": "http://www.portalfiscal.inf.br/nfe",
                                "white_space": "preserve",
                                "pattern": r"^(?:0|0\.[0-9]{2}|[1-9]{1}[0-9]{0,12}(\.[0-9]{2})?)$",
                            }
                        )

                    @dataclass(kw_only=True)
                    class COFINSQtde:
                        """
                        :ivar cst: Código de Situação Tributária do
                            COFINS. 03 - Operação Tributável - Base de
                            Calculo = Quantidade Vendida x Alíquota por
                            Unidade de Produto;
                        :ivar q_bcprod: Quantidade Vendida (NT2011/004)
                        :ivar v_aliq_prod: Alíquota do COFINS (em reais)
                            (NT2011/004)
                        :ivar v_cofins: Valor do COFINS
                        """

                        cst: COFINSQtdeCST = field(
                            metadata={
                                "name": "CST",
                                "type": "Element",
                                "namespace": "http://www.portalfiscal.inf.br/nfe",
                            }
                        )
                        q_bcprod: str = field(
                            metadata={
                                "name": "qBCProd",
                                "type": "Element",
                                "namespace": "http://www.portalfiscal.inf.br/nfe",
                                "white_space": "preserve",
                                "pattern": r"^(?:0|0\.[0-9]{1,4}|[1-9]{1}[0-9]{0,11}|[1-9]{1}[0-9]{0,11}(\.[0-9]{1,4})?)$",
                            }
                        )
                        v_aliq_prod: str = field(
                            metadata={
                                "name": "vAliqProd",
                                "type": "Element",
                                "namespace": "http://www.portalfiscal.inf.br/nfe",
                                "white_space": "preserve",
                                "pattern": r"^(?:0|0\.[0-9]{1,4}|[1-9]{1}[0-9]{0,10}|[1-9]{1}[0-9]{0,10}(\.[0-9]{1,4})?)$",
                            }
                        )
                        v_cofins: str = field(
                            metadata={
                                "name": "vCOFINS",
                                "type": "Element",
                                "namespace": "http://www.portalfiscal.inf.br/nfe",
                                "white_space": "preserve",
                                "pattern": r"^(?:0|0\.[0-9]{2}|[1-9]{1}[0-9]{0,12}(\.[0-9]{2})?)$",
                            }
                        )

                    @dataclass(kw_only=True)
                    class COFINSNT:
                        """
                        :ivar cst: Código de Situação Tributária do
                            COFINS: 04 - Operação Tributável -
                            Tributação Monofásica - (Alíquota Zero); 05
                            - Operação Tributável (ST); 06 - Operação
                            Tributável - Alíquota Zero; 07 - Operação
                            Isenta da contribuição; 08 - Operação Sem
                            Incidência da contribuição; 09 - Operação
                            com suspensão da contribuição;
                        """

                        cst: COFINSNTCST = field(
                            metadata={
                                "name": "CST",
                                "type": "Element",
                                "namespace": "http://www.portalfiscal.inf.br/nfe",
                                "white_space": "preserve",
                            }
                        )

                    @dataclass(kw_only=True)
                    class COFINSOutr:
                        """
                        :ivar cst: Código de Situação Tributária do
                            COFINS: 49 - Outras Operações de Saída 50 -
                            Operação com Direito a Crédito - Vinculada
                            Exclusivamente a Receita Tributada no
                            Mercado Interno 51 - Operação com Direito a
                            Crédito – Vinculada Exclusivamente a Receita
                            Não Tributada no Mercado Interno 52 -
                            Operação com Direito a Crédito - Vinculada
                            Exclusivamente a Receita de Exportação 53 -
                            Operação com Direito a Crédito - Vinculada a
                            Receitas Tributadas e Não-Tributadas no
                            Mercado Interno 54 - Operação com Direito a
                            Crédito - Vinculada a Receitas Tributadas no
                            Mercado Interno e de Exportação 55 -
                            Operação com Direito a Crédito - Vinculada a
                            Receitas Não-Tributadas no Mercado Interno e
                            de Exportação 56 - Operação com Direito a
                            Crédito - Vinculada a Receitas Tributadas e
                            Não-Tributadas no Mercado Interno, e de
                            Exportação 60 - Crédito Presumido - Operação
                            de Aquisição Vinculada Exclusivamente a
                            Receita Tributada no Mercado Interno 61 -
                            Crédito Presumido - Operação de Aquisição
                            Vinculada Exclusivamente a Receita Não-
                            Tributada no Mercado Interno 62 - Crédito
                            Presumido - Operação de Aquisição Vinculada
                            Exclusivamente a Receita de Exportação 63 -
                            Crédito Presumido - Operação de Aquisição
                            Vinculada a Receitas Tributadas e Não-
                            Tributadas no Mercado Interno 64 - Crédito
                            Presumido - Operação de Aquisição Vinculada
                            a Receitas Tributadas no Mercado Interno e
                            de Exportação 65 - Crédito Presumido -
                            Operação de Aquisição Vinculada a Receitas
                            Não-Tributadas no Mercado Interno e de
                            Exportação 66 - Crédito Presumido - Operação
                            de Aquisição Vinculada a Receitas Tributadas
                            e Não-Tributadas no Mercado Interno, e de
                            Exportação 67 - Crédito Presumido - Outras
                            Operações 70 - Operação de Aquisição sem
                            Direito a Crédito 71 - Operação de Aquisição
                            com Isenção 72 - Operação de Aquisição com
                            Suspensão 73 - Operação de Aquisição a
                            Alíquota Zero 74 - Operação de Aquisição sem
                            Incidência da Contribuição 75 - Operação de
                            Aquisição por Substituição Tributária 98 -
                            Outras Operações de Entrada 99 - Outras
                            Operações.
                        :ivar v_bc: Valor da BC do COFINS
                        :ivar p_cofins: Alíquota do COFINS (em
                            percentual)
                        :ivar q_bcprod: Quantidade Vendida (NT2011/004)
                        :ivar v_aliq_prod: Alíquota do COFINS (em reais)
                            (NT2011/004)
                        :ivar v_cofins: Valor do COFINS
                        """

                        cst: COFINSOutrCST = field(
                            metadata={
                                "name": "CST",
                                "type": "Element",
                                "namespace": "http://www.portalfiscal.inf.br/nfe",
                                "white_space": "preserve",
                            }
                        )
                        v_bc: str | None = field(
                            default=None,
                            metadata={
                                "name": "vBC",
                                "type": "Element",
                                "namespace": "http://www.portalfiscal.inf.br/nfe",
                                "white_space": "preserve",
                                "pattern": r"^(?:0|0\.[0-9]{2}|[1-9]{1}[0-9]{0,12}(\.[0-9]{2})?)$",
                            },
                        )
                        p_cofins: str | None = field(
                            default=None,
                            metadata={
                                "name": "pCOFINS",
                                "type": "Element",
                                "namespace": "http://www.portalfiscal.inf.br/nfe",
                                "white_space": "preserve",
                                "pattern": r"^(?:0|0\.[0-9]{2,4}|[1-9]{1}[0-9]{0,2}(\.[0-9]{2,4})?)$",
                            },
                        )
                        q_bcprod: str | None = field(
                            default=None,
                            metadata={
                                "name": "qBCProd",
                                "type": "Element",
                                "namespace": "http://www.portalfiscal.inf.br/nfe",
                                "white_space": "preserve",
                                "pattern": r"^(?:0|0\.[0-9]{1,4}|[1-9]{1}[0-9]{0,11}|[1-9]{1}[0-9]{0,11}(\.[0-9]{1,4})?)$",
                            },
                        )
                        v_aliq_prod: str | None = field(
                            default=None,
                            metadata={
                                "name": "vAliqProd",
                                "type": "Element",
                                "namespace": "http://www.portalfiscal.inf.br/nfe",
                                "white_space": "preserve",
                                "pattern": r"^(?:0|0\.[0-9]{1,4}|[1-9]{1}[0-9]{0,10}|[1-9]{1}[0-9]{0,10}(\.[0-9]{1,4})?)$",
                            },
                        )
                        v_cofins: str = field(
                            metadata={
                                "name": "vCOFINS",
                                "type": "Element",
                                "namespace": "http://www.portalfiscal.inf.br/nfe",
                                "white_space": "preserve",
                                "pattern": r"^(?:0|0\.[0-9]{2}|[1-9]{1}[0-9]{0,12}(\.[0-9]{2})?)$",
                            }
                        )

                @dataclass(kw_only=True)
                class COFINSST:
                    """
                    :ivar v_bc: Valor da BC do COFINS ST
                    :ivar p_cofins: Alíquota do COFINS ST(em percentual)
                    :ivar q_bcprod: Quantidade Vendida
                    :ivar v_aliq_prod: Alíquota do COFINS ST(em reais)
                    :ivar v_cofins: Valor do COFINS ST
                    :ivar ind_soma_cofinsst: Indica se o valor da COFINS
                        ST compõe o valor total da NFe
                    """

                    v_bc: str | None = field(
                        default=None,
                        metadata={
                            "name": "vBC",
                            "type": "Element",
                            "namespace": "http://www.portalfiscal.inf.br/nfe",
                            "white_space": "preserve",
                            "pattern": r"^(?:0|0\.[0-9]{2}|[1-9]{1}[0-9]{0,12}(\.[0-9]{2})?)$",
                        },
                    )
                    p_cofins: str | None = field(
                        default=None,
                        metadata={
                            "name": "pCOFINS",
                            "type": "Element",
                            "namespace": "http://www.portalfiscal.inf.br/nfe",
                            "white_space": "preserve",
                            "pattern": r"^(?:0|0\.[0-9]{2,4}|[1-9]{1}[0-9]{0,2}(\.[0-9]{2,4})?)$",
                        },
                    )
                    q_bcprod: str | None = field(
                        default=None,
                        metadata={
                            "name": "qBCProd",
                            "type": "Element",
                            "namespace": "http://www.portalfiscal.inf.br/nfe",
                            "white_space": "preserve",
                            "pattern": r"^(?:0|0\.[0-9]{1,4}|[1-9]{1}[0-9]{0,11}|[1-9]{1}[0-9]{0,11}(\.[0-9]{4})?)$",
                        },
                    )
                    v_aliq_prod: str | None = field(
                        default=None,
                        metadata={
                            "name": "vAliqProd",
                            "type": "Element",
                            "namespace": "http://www.portalfiscal.inf.br/nfe",
                            "white_space": "preserve",
                            "pattern": r"^(?:0|0\.[0-9]{4}|[1-9]{1}[0-9]{0,10}(\.[0-9]{4})?)$",
                        },
                    )
                    v_cofins: str = field(
                        metadata={
                            "name": "vCOFINS",
                            "type": "Element",
                            "namespace": "http://www.portalfiscal.inf.br/nfe",
                            "white_space": "preserve",
                            "pattern": r"^(?:0|0\.[0-9]{2}|[1-9]{1}[0-9]{0,12}(\.[0-9]{2})?)$",
                        }
                    )
                    ind_soma_cofinsst: COFINSSTindSomaCOFINSST | None = field(
                        default=None,
                        metadata={
                            "name": "indSomaCOFINSST",
                            "type": "Element",
                            "namespace": "http://www.portalfiscal.inf.br/nfe",
                            "white_space": "preserve",
                        },
                    )

                @dataclass(kw_only=True)
                class ICMSUFDest:
                    """
                    :ivar v_bcufdest: Valor da Base de Cálculo do ICMS
                        na UF do destinatário.
                    :ivar v_bcfcpufdest: Valor da Base de Cálculo do FCP
                        na UF do destinatário.
                    :ivar p_fcpufdest: Percentual adicional inserido na
                        alíquota interna da UF de destino, relativo ao
                        Fundo de Combate à Pobreza (FCP) naquela UF.
                    :ivar p_icmsufdest: Alíquota adotada nas operações
                        internas na UF do destinatário para o produto /
                        mercadoria.
                    :ivar p_icmsinter: Alíquota interestadual das UF
                        envolvidas: - 4% alíquota interestadual para
                        produtos importados; - 7% para os Estados de
                        origem do Sul e Sudeste (exceto ES), destinado
                        para os Estados do Norte e Nordeste  ou ES; -
                        12% para os demais casos.
                    :ivar p_icmsinter_part: Percentual de partilha para
                        a UF do destinatário: - 40% em 2016; - 60% em
                        2017; - 80% em 2018; - 100% a partir de 2019.
                    :ivar v_fcpufdest: Valor do ICMS relativo ao Fundo
                        de Combate à Pobreza (FCP) da UF de destino.
                    :ivar v_icmsufdest: Valor do ICMS de partilha para a
                        UF do destinatário.
                    :ivar v_icmsufremet: Valor do ICMS de partilha para
                        a UF do remetente. Nota: A partir de 2019, este
                        valor será zero.
                    """

                    v_bcufdest: str = field(
                        metadata={
                            "name": "vBCUFDest",
                            "type": "Element",
                            "namespace": "http://www.portalfiscal.inf.br/nfe",
                            "white_space": "preserve",
                            "pattern": r"^(?:0|0\.[0-9]{2}|[1-9]{1}[0-9]{0,12}(\.[0-9]{2})?)$",
                        }
                    )
                    v_bcfcpufdest: str | None = field(
                        default=None,
                        metadata={
                            "name": "vBCFCPUFDest",
                            "type": "Element",
                            "namespace": "http://www.portalfiscal.inf.br/nfe",
                            "white_space": "preserve",
                            "pattern": r"^(?:0|0\.[0-9]{2}|[1-9]{1}[0-9]{0,12}(\.[0-9]{2})?)$",
                        },
                    )
                    p_fcpufdest: str | None = field(
                        default=None,
                        metadata={
                            "name": "pFCPUFDest",
                            "type": "Element",
                            "namespace": "http://www.portalfiscal.inf.br/nfe",
                            "white_space": "preserve",
                            "pattern": r"^(?:0|0\.[0-9]{2,4}|[1-9]{1}[0-9]{0,2}(\.[0-9]{2,4})?)$",
                        },
                    )
                    p_icmsufdest: str = field(
                        metadata={
                            "name": "pICMSUFDest",
                            "type": "Element",
                            "namespace": "http://www.portalfiscal.inf.br/nfe",
                            "white_space": "preserve",
                            "pattern": r"^(?:0|0\.[0-9]{2,4}|[1-9]{1}[0-9]{0,2}(\.[0-9]{2,4})?)$",
                        }
                    )
                    p_icmsinter: ICMSUFDestpICMSInter = field(
                        metadata={
                            "name": "pICMSInter",
                            "type": "Element",
                            "namespace": "http://www.portalfiscal.inf.br/nfe",
                            "white_space": "preserve",
                        }
                    )
                    p_icmsinter_part: str = field(
                        metadata={
                            "name": "pICMSInterPart",
                            "type": "Element",
                            "namespace": "http://www.portalfiscal.inf.br/nfe",
                            "white_space": "preserve",
                            "pattern": r"^(?:0|0\.[0-9]{2,4}|[1-9]{1}[0-9]{0,2}(\.[0-9]{2,4})?)$",
                        }
                    )
                    v_fcpufdest: str | None = field(
                        default=None,
                        metadata={
                            "name": "vFCPUFDest",
                            "type": "Element",
                            "namespace": "http://www.portalfiscal.inf.br/nfe",
                            "white_space": "preserve",
                            "pattern": r"^(?:0|0\.[0-9]{2}|[1-9]{1}[0-9]{0,12}(\.[0-9]{2})?)$",
                        },
                    )
                    v_icmsufdest: str = field(
                        metadata={
                            "name": "vICMSUFDest",
                            "type": "Element",
                            "namespace": "http://www.portalfiscal.inf.br/nfe",
                            "white_space": "preserve",
                            "pattern": r"^(?:0|0\.[0-9]{2}|[1-9]{1}[0-9]{0,12}(\.[0-9]{2})?)$",
                        }
                    )
                    v_icmsufremet: str = field(
                        metadata={
                            "name": "vICMSUFRemet",
                            "type": "Element",
                            "namespace": "http://www.portalfiscal.inf.br/nfe",
                            "white_space": "preserve",
                            "pattern": r"^(?:0|0\.[0-9]{2}|[1-9]{1}[0-9]{0,12}(\.[0-9]{2})?)$",
                        }
                    )

                @dataclass(kw_only=True)
                class ICMS:
                    """
                    :ivar icms00: Tributação pelo ICMS 00 - Tributada
                        integralmente
                    :ivar icms02: Tributação monofásica própria sobre
                        combustíveis
                    :ivar icms10: Tributação pelo ICMS 10 - Tributada e
                        com cobrança do ICMS por substituição tributária
                    :ivar icms15: Tributação monofásica própria e com
                        responsabilidade pela retenção sobre
                        combustíveis
                    :ivar icms20: Tributação pelo ICMS 20 - Com redução
                        de base de cálculo
                    :ivar icms30: Tributação pelo ICMS 30 - Isenta ou
                        não tributada e com cobrança do ICMS por
                        substituição tributária
                    :ivar icms40: Tributação pelo ICMS 40 - Isenta 41 -
                        Não tributada 50 - Suspensão
                    :ivar icms51: Tributação pelo ICMS 51 - Diferimento.
                        A exigência do preenchimento das informações do
                        ICMS diferido fica à critério de cada UF.
                    :ivar icms53: Tributação monofásica sobre
                        combustíveis com recolhimento diferido
                    :ivar icms60: Tributação pelo ICMS 60 - ICMS cobrado
                        anteriormente por substituição tributária
                    :ivar icms61: Tributação monofásica sobre
                        combustíveis cobrada anteriormente;
                    :ivar icms70: Tributação pelo ICMS 70 - Com redução
                        de base de cálculo e cobrança do ICMS por
                        substituição tributária
                    :ivar icms90: Tributação pelo ICMS 90 - Outras
                    :ivar icmspart: Partilha do ICMS entre a UF de
                        origem e UF de destino ou a UF definida na
                        legislação Operação interestadual para
                        consumidor final com partilha do ICMS  devido na
                        operação entre a UF de origem e a UF do
                        destinatário ou ou a UF definida na legislação.
                        (Ex. UF da concessionária de entrega do
                        veículos)
                    :ivar icmsst: Grupo de informação do ICMSST devido
                        para a UF de destino, nas operações
                        interestaduais de produtos que tiveram retenção
                        antecipada de ICMS por ST na UF do remetente.
                        Repasse via Substituto Tributário.
                    :ivar icmssn101: Tributação do ICMS pelo SIMPLES
                        NACIONAL e CSOSN=101 (v.2.0)
                    :ivar icmssn102: Tributação do ICMS pelo SIMPLES
                        NACIONAL e CSOSN=102, 103, 300 ou 400 (v.2.0))
                    :ivar icmssn201: Tributação do ICMS pelo SIMPLES
                        NACIONAL e CSOSN=201 (v.2.0)
                    :ivar icmssn202: Tributação do ICMS pelo SIMPLES
                        NACIONAL e CSOSN=202 ou 203 (v.2.0)
                    :ivar icmssn500: Tributação do ICMS pelo SIMPLES
                        NACIONAL,CRT=1 – Simples Nacional e CSOSN=500
                        (v.2.0)
                    :ivar icmssn900: Tributação do ICMS pelo SIMPLES
                        NACIONAL, CRT=1 – Simples Nacional, CRT=4 - MEI
                        e CSOSN=900 (v2.0)
                    :ivar icmsprevisto_pagto_antecip: Grupo do ICMS
                        Previsto no Pagamento Antecipado
                    """

                    icms00: TNFe.InfNFe.Det.Imposto.ICMS.ICMS00 | None = field(
                        default=None,
                        metadata={
                            "name": "ICMS00",
                            "type": "Element",
                            "namespace": "http://www.portalfiscal.inf.br/nfe",
                        },
                    )
                    icms02: TNFe.InfNFe.Det.Imposto.ICMS.ICMS02 | None = field(
                        default=None,
                        metadata={
                            "name": "ICMS02",
                            "type": "Element",
                            "namespace": "http://www.portalfiscal.inf.br/nfe",
                        },
                    )
                    icms10: TNFe.InfNFe.Det.Imposto.ICMS.ICMS10 | None = field(
                        default=None,
                        metadata={
                            "name": "ICMS10",
                            "type": "Element",
                            "namespace": "http://www.portalfiscal.inf.br/nfe",
                        },
                    )
                    icms15: TNFe.InfNFe.Det.Imposto.ICMS.ICMS15 | None = field(
                        default=None,
                        metadata={
                            "name": "ICMS15",
                            "type": "Element",
                            "namespace": "http://www.portalfiscal.inf.br/nfe",
                        },
                    )
                    icms20: TNFe.InfNFe.Det.Imposto.ICMS.ICMS20 | None = field(
                        default=None,
                        metadata={
                            "name": "ICMS20",
                            "type": "Element",
                            "namespace": "http://www.portalfiscal.inf.br/nfe",
                        },
                    )
                    icms30: TNFe.InfNFe.Det.Imposto.ICMS.ICMS30 | None = field(
                        default=None,
                        metadata={
                            "name": "ICMS30",
                            "type": "Element",
                            "namespace": "http://www.portalfiscal.inf.br/nfe",
                        },
                    )
                    icms40: TNFe.InfNFe.Det.Imposto.ICMS.ICMS40 | None = field(
                        default=None,
                        metadata={
                            "name": "ICMS40",
                            "type": "Element",
                            "namespace": "http://www.portalfiscal.inf.br/nfe",
                        },
                    )
                    icms51: TNFe.InfNFe.Det.Imposto.ICMS.ICMS51 | None = field(
                        default=None,
                        metadata={
                            "name": "ICMS51",
                            "type": "Element",
                            "namespace": "http://www.portalfiscal.inf.br/nfe",
                        },
                    )
                    icms53: TNFe.InfNFe.Det.Imposto.ICMS.ICMS53 | None = field(
                        default=None,
                        metadata={
                            "name": "ICMS53",
                            "type": "Element",
                            "namespace": "http://www.portalfiscal.inf.br/nfe",
                        },
                    )
                    icms60: TNFe.InfNFe.Det.Imposto.ICMS.ICMS60 | None = field(
                        default=None,
                        metadata={
                            "name": "ICMS60",
                            "type": "Element",
                            "namespace": "http://www.portalfiscal.inf.br/nfe",
                        },
                    )
                    icms61: TNFe.InfNFe.Det.Imposto.ICMS.ICMS61 | None = field(
                        default=None,
                        metadata={
                            "name": "ICMS61",
                            "type": "Element",
                            "namespace": "http://www.portalfiscal.inf.br/nfe",
                        },
                    )
                    icms70: TNFe.InfNFe.Det.Imposto.ICMS.ICMS70 | None = field(
                        default=None,
                        metadata={
                            "name": "ICMS70",
                            "type": "Element",
                            "namespace": "http://www.portalfiscal.inf.br/nfe",
                        },
                    )
                    icms90: TNFe.InfNFe.Det.Imposto.ICMS.ICMS90 | None = field(
                        default=None,
                        metadata={
                            "name": "ICMS90",
                            "type": "Element",
                            "namespace": "http://www.portalfiscal.inf.br/nfe",
                        },
                    )
                    icmspart: TNFe.InfNFe.Det.Imposto.ICMS.ICMSPart | None = (
                        field(
                            default=None,
                            metadata={
                                "name": "ICMSPart",
                                "type": "Element",
                                "namespace": "http://www.portalfiscal.inf.br/nfe",
                            },
                        )
                    )
                    icmsst: TNFe.InfNFe.Det.Imposto.ICMS.ICMSST | None = field(
                        default=None,
                        metadata={
                            "name": "ICMSST",
                            "type": "Element",
                            "namespace": "http://www.portalfiscal.inf.br/nfe",
                        },
                    )
                    icmssn101: (
                        TNFe.InfNFe.Det.Imposto.ICMS.ICMSSN101 | None
                    ) = field(
                        default=None,
                        metadata={
                            "name": "ICMSSN101",
                            "type": "Element",
                            "namespace": "http://www.portalfiscal.inf.br/nfe",
                        },
                    )
                    icmssn102: (
                        TNFe.InfNFe.Det.Imposto.ICMS.ICMSSN102 | None
                    ) = field(
                        default=None,
                        metadata={
                            "name": "ICMSSN102",
                            "type": "Element",
                            "namespace": "http://www.portalfiscal.inf.br/nfe",
                        },
                    )
                    icmssn201: (
                        TNFe.InfNFe.Det.Imposto.ICMS.ICMSSN201 | None
                    ) = field(
                        default=None,
                        metadata={
                            "name": "ICMSSN201",
                            "type": "Element",
                            "namespace": "http://www.portalfiscal.inf.br/nfe",
                        },
                    )
                    icmssn202: (
                        TNFe.InfNFe.Det.Imposto.ICMS.ICMSSN202 | None
                    ) = field(
                        default=None,
                        metadata={
                            "name": "ICMSSN202",
                            "type": "Element",
                            "namespace": "http://www.portalfiscal.inf.br/nfe",
                        },
                    )
                    icmssn500: (
                        TNFe.InfNFe.Det.Imposto.ICMS.ICMSSN500 | None
                    ) = field(
                        default=None,
                        metadata={
                            "name": "ICMSSN500",
                            "type": "Element",
                            "namespace": "http://www.portalfiscal.inf.br/nfe",
                        },
                    )
                    icmssn900: (
                        TNFe.InfNFe.Det.Imposto.ICMS.ICMSSN900 | None
                    ) = field(
                        default=None,
                        metadata={
                            "name": "ICMSSN900",
                            "type": "Element",
                            "namespace": "http://www.portalfiscal.inf.br/nfe",
                        },
                    )
                    icmsprevisto_pagto_antecip: (
                        TNFe.InfNFe.Det.Imposto.ICMS.ICMSPrevistoPagtoAntecip
                        | None
                    ) = field(
                        default=None,
                        metadata={
                            "name": "ICMSPrevistoPagtoAntecip",
                            "type": "Element",
                            "namespace": "http://www.portalfiscal.inf.br/nfe",
                        },
                    )

                    @dataclass(kw_only=True)
                    class ICMS00:
                        """
                        :ivar orig: origem da mercadoria: 0 - Nacional 1
                            - Estrangeira - Importação direta 2 -
                            Estrangeira - Adquirida no mercado interno
                        :ivar cst: Tributação pelo ICMS 00 - Tributada
                            integralmente
                        :ivar mod_bc: Modalidade de determinação da BC
                            do ICMS: 0 - Margem Valor Agregado (%); 1 -
                            Pauta (valor); 2 - Preço Tabelado Máximo
                            (valor); 3 - Valor da Operação.
                        :ivar v_bc: Valor da BC do ICMS
                        :ivar p_icms: Alíquota do ICMS
                        :ivar v_icms: Valor do ICMS
                        :ivar p_fcp: Percentual de ICMS relativo ao
                            Fundo de Combate à Pobreza (FCP).
                        :ivar v_fcp: Valor do ICMS relativo ao Fundo de
                            Combate à Pobreza (FCP).
                        """

                        orig: Torig = field(
                            metadata={
                                "type": "Element",
                                "namespace": "http://www.portalfiscal.inf.br/nfe",
                            }
                        )
                        cst: ICMS00CST = field(
                            metadata={
                                "name": "CST",
                                "type": "Element",
                                "namespace": "http://www.portalfiscal.inf.br/nfe",
                                "white_space": "preserve",
                            }
                        )
                        mod_bc: ICMS00modBC = field(
                            metadata={
                                "name": "modBC",
                                "type": "Element",
                                "namespace": "http://www.portalfiscal.inf.br/nfe",
                                "white_space": "preserve",
                            }
                        )
                        v_bc: str = field(
                            metadata={
                                "name": "vBC",
                                "type": "Element",
                                "namespace": "http://www.portalfiscal.inf.br/nfe",
                                "white_space": "preserve",
                                "pattern": r"^(?:0|0\.[0-9]{2}|[1-9]{1}[0-9]{0,12}(\.[0-9]{2})?)$",
                            }
                        )
                        p_icms: str = field(
                            metadata={
                                "name": "pICMS",
                                "type": "Element",
                                "namespace": "http://www.portalfiscal.inf.br/nfe",
                                "white_space": "preserve",
                                "pattern": r"^(?:0|0\.[0-9]{2,4}|[1-9]{1}[0-9]{0,2}(\.[0-9]{2,4})?)$",
                            }
                        )
                        v_icms: str = field(
                            metadata={
                                "name": "vICMS",
                                "type": "Element",
                                "namespace": "http://www.portalfiscal.inf.br/nfe",
                                "white_space": "preserve",
                                "pattern": r"^(?:0|0\.[0-9]{2}|[1-9]{1}[0-9]{0,12}(\.[0-9]{2})?)$",
                            }
                        )
                        p_fcp: str | None = field(
                            default=None,
                            metadata={
                                "name": "pFCP",
                                "type": "Element",
                                "namespace": "http://www.portalfiscal.inf.br/nfe",
                                "white_space": "preserve",
                                "pattern": r"^(?:0\.[0-9]{2,4}|[1-9]{1}[0-9]{0,2}(\.[0-9]{2,4})?)$",
                            },
                        )
                        v_fcp: str | None = field(
                            default=None,
                            metadata={
                                "name": "vFCP",
                                "type": "Element",
                                "namespace": "http://www.portalfiscal.inf.br/nfe",
                                "white_space": "preserve",
                                "pattern": r"^(?:0|0\.[0-9]{2}|[1-9]{1}[0-9]{0,12}(\.[0-9]{2})?)$",
                            },
                        )

                    @dataclass(kw_only=True)
                    class ICMS02:
                        """
                        :ivar orig: origem da mercadoria
                        :ivar cst: Tributação pelo ICMS 02= Tributação
                            monofásica própria sobre combustíveis;
                        :ivar q_bcmono: Quantidade tributada.
                        :ivar ad_rem_icms: Alíquota ad rem do imposto.
                        :ivar v_icmsmono: Valor do ICMS própri
                        """

                        orig: Torig = field(
                            metadata={
                                "type": "Element",
                                "namespace": "http://www.portalfiscal.inf.br/nfe",
                            }
                        )
                        cst: ICMS02CST = field(
                            metadata={
                                "name": "CST",
                                "type": "Element",
                                "namespace": "http://www.portalfiscal.inf.br/nfe",
                                "white_space": "preserve",
                            }
                        )
                        q_bcmono: str | None = field(
                            default=None,
                            metadata={
                                "name": "qBCMono",
                                "type": "Element",
                                "namespace": "http://www.portalfiscal.inf.br/nfe",
                                "white_space": "preserve",
                                "pattern": r"^(?:0|0\.[0-9]{1,4}|[1-9]{1}[0-9]{0,10}|[1-9]{1}[0-9]{0,10}(\.[0-9]{1,4})?)$",
                            },
                        )
                        ad_rem_icms: str = field(
                            metadata={
                                "name": "adRemICMS",
                                "type": "Element",
                                "namespace": "http://www.portalfiscal.inf.br/nfe",
                                "white_space": "preserve",
                                "pattern": r"^(?:0|0\.[0-9]{2,4}|[1-9]{1}[0-9]{0,2}(\.[0-9]{2,4})?)$",
                            }
                        )
                        v_icmsmono: str = field(
                            metadata={
                                "name": "vICMSMono",
                                "type": "Element",
                                "namespace": "http://www.portalfiscal.inf.br/nfe",
                                "white_space": "preserve",
                                "pattern": r"^(?:0|0\.[0-9]{2}|[1-9]{1}[0-9]{0,12}(\.[0-9]{2})?)$",
                            }
                        )

                    @dataclass(kw_only=True)
                    class ICMS10:
                        """
                        :ivar orig: origem da mercadoria: 0 - Nacional 1
                            - Estrangeira - Importação direta 2 -
                            Estrangeira - Adquirida no mercado interno
                        :ivar cst: 10 - Tributada e com cobrança do ICMS
                            por substituição tributária
                        :ivar mod_bc: Modalidade de determinação da BC
                            do ICMS: 0 - Margem Valor Agregado (%); 1 -
                            Pauta (valor); 2 - Preço Tabelado Máximo
                            (valor); 3 - Valor da Operação.
                        :ivar v_bc: Valor da BC do ICMS
                        :ivar p_icms: Alíquota do ICMS
                        :ivar v_icms: Valor do ICMS
                        :ivar v_bcfcp: Valor da Base de cálculo do FCP.
                        :ivar p_fcp: Percentual de ICMS relativo ao
                            Fundo de Combate à Pobreza (FCP).
                        :ivar v_fcp: Valor do ICMS relativo ao Fundo de
                            Combate à Pobreza (FCP).
                        :ivar mod_bcst: Modalidade de determinação da BC
                            do ICMS ST: 0 – Preço tabelado ou máximo
                            sugerido; 1 - Lista Negativa (valor); 2 -
                            Lista Positiva (valor); 3 - Lista Neutra
                            (valor); 4 - Margem Valor Agregado (%); 5 -
                            Pauta (valor) 6-Valor da Operação;
                        :ivar p_mvast: Percentual da Margem de Valor
                            Adicionado ICMS ST
                        :ivar p_red_bcst: Percentual de redução da BC
                            ICMS ST
                        :ivar v_bcst: Valor da BC do ICMS ST
                        :ivar p_icmsst: Alíquota do ICMS ST
                        :ivar v_icmsst: Valor do ICMS ST
                        :ivar v_bcfcpst: Valor da Base de cálculo do FCP
                            retido por substituicao tributaria.
                        :ivar p_fcpst: Percentual de FCP retido por
                            substituição tributária.
                        :ivar v_fcpst: Valor do FCP retido por
                            substituição tributária.
                        :ivar v_icmsstdeson: Valor do ICMS-ST
                            desonerado.
                        :ivar mot_des_icmsst: Motivo da desoneração do
                            ICMS-ST: 3-Uso na agropecuária; 9-Outros;
                            12-Fomento agropecuário.
                        """

                        orig: Torig = field(
                            metadata={
                                "type": "Element",
                                "namespace": "http://www.portalfiscal.inf.br/nfe",
                            }
                        )
                        cst: ICMS10CST = field(
                            metadata={
                                "name": "CST",
                                "type": "Element",
                                "namespace": "http://www.portalfiscal.inf.br/nfe",
                                "white_space": "preserve",
                            }
                        )
                        mod_bc: ICMS10modBC = field(
                            metadata={
                                "name": "modBC",
                                "type": "Element",
                                "namespace": "http://www.portalfiscal.inf.br/nfe",
                                "white_space": "preserve",
                            }
                        )
                        v_bc: str = field(
                            metadata={
                                "name": "vBC",
                                "type": "Element",
                                "namespace": "http://www.portalfiscal.inf.br/nfe",
                                "white_space": "preserve",
                                "pattern": r"^(?:0|0\.[0-9]{2}|[1-9]{1}[0-9]{0,12}(\.[0-9]{2})?)$",
                            }
                        )
                        p_icms: str = field(
                            metadata={
                                "name": "pICMS",
                                "type": "Element",
                                "namespace": "http://www.portalfiscal.inf.br/nfe",
                                "white_space": "preserve",
                                "pattern": r"^(?:0|0\.[0-9]{2,4}|[1-9]{1}[0-9]{0,2}(\.[0-9]{2,4})?)$",
                            }
                        )
                        v_icms: str = field(
                            metadata={
                                "name": "vICMS",
                                "type": "Element",
                                "namespace": "http://www.portalfiscal.inf.br/nfe",
                                "white_space": "preserve",
                                "pattern": r"^(?:0|0\.[0-9]{2}|[1-9]{1}[0-9]{0,12}(\.[0-9]{2})?)$",
                            }
                        )
                        v_bcfcp: str | None = field(
                            default=None,
                            metadata={
                                "name": "vBCFCP",
                                "type": "Element",
                                "namespace": "http://www.portalfiscal.inf.br/nfe",
                                "white_space": "preserve",
                                "pattern": r"^(?:0|0\.[0-9]{2}|[1-9]{1}[0-9]{0,12}(\.[0-9]{2})?)$",
                            },
                        )
                        p_fcp: str | None = field(
                            default=None,
                            metadata={
                                "name": "pFCP",
                                "type": "Element",
                                "namespace": "http://www.portalfiscal.inf.br/nfe",
                                "white_space": "preserve",
                                "pattern": r"^(?:0\.[0-9]{2,4}|[1-9]{1}[0-9]{0,2}(\.[0-9]{2,4})?)$",
                            },
                        )
                        v_fcp: str | None = field(
                            default=None,
                            metadata={
                                "name": "vFCP",
                                "type": "Element",
                                "namespace": "http://www.portalfiscal.inf.br/nfe",
                                "white_space": "preserve",
                                "pattern": r"^(?:0|0\.[0-9]{2}|[1-9]{1}[0-9]{0,12}(\.[0-9]{2})?)$",
                            },
                        )
                        mod_bcst: ICMS10modBCST = field(
                            metadata={
                                "name": "modBCST",
                                "type": "Element",
                                "namespace": "http://www.portalfiscal.inf.br/nfe",
                                "white_space": "preserve",
                            }
                        )
                        p_mvast: str | None = field(
                            default=None,
                            metadata={
                                "name": "pMVAST",
                                "type": "Element",
                                "namespace": "http://www.portalfiscal.inf.br/nfe",
                                "white_space": "preserve",
                                "pattern": r"^(?:0\.[0-9]{2,4}|[1-9]{1}[0-9]{0,2}(\.[0-9]{2,4})?)$",
                            },
                        )
                        p_red_bcst: str | None = field(
                            default=None,
                            metadata={
                                "name": "pRedBCST",
                                "type": "Element",
                                "namespace": "http://www.portalfiscal.inf.br/nfe",
                                "white_space": "preserve",
                                "pattern": r"^(?:0\.[0-9]{2,4}|[1-9]{1}[0-9]{0,2}(\.[0-9]{2,4})?)$",
                            },
                        )
                        v_bcst: str = field(
                            metadata={
                                "name": "vBCST",
                                "type": "Element",
                                "namespace": "http://www.portalfiscal.inf.br/nfe",
                                "white_space": "preserve",
                                "pattern": r"^(?:0|0\.[0-9]{2}|[1-9]{1}[0-9]{0,12}(\.[0-9]{2})?)$",
                            }
                        )
                        p_icmsst: str = field(
                            metadata={
                                "name": "pICMSST",
                                "type": "Element",
                                "namespace": "http://www.portalfiscal.inf.br/nfe",
                                "white_space": "preserve",
                                "pattern": r"^(?:0|0\.[0-9]{2,4}|[1-9]{1}[0-9]{0,2}(\.[0-9]{2,4})?)$",
                            }
                        )
                        v_icmsst: str = field(
                            metadata={
                                "name": "vICMSST",
                                "type": "Element",
                                "namespace": "http://www.portalfiscal.inf.br/nfe",
                                "white_space": "preserve",
                                "pattern": r"^(?:0|0\.[0-9]{2}|[1-9]{1}[0-9]{0,12}(\.[0-9]{2})?)$",
                            }
                        )
                        v_bcfcpst: str | None = field(
                            default=None,
                            metadata={
                                "name": "vBCFCPST",
                                "type": "Element",
                                "namespace": "http://www.portalfiscal.inf.br/nfe",
                                "white_space": "preserve",
                                "pattern": r"^(?:0|0\.[0-9]{2}|[1-9]{1}[0-9]{0,12}(\.[0-9]{2})?)$",
                            },
                        )
                        p_fcpst: str | None = field(
                            default=None,
                            metadata={
                                "name": "pFCPST",
                                "type": "Element",
                                "namespace": "http://www.portalfiscal.inf.br/nfe",
                                "white_space": "preserve",
                                "pattern": r"^(?:0\.[0-9]{2,4}|[1-9]{1}[0-9]{0,2}(\.[0-9]{2,4})?)$",
                            },
                        )
                        v_fcpst: str | None = field(
                            default=None,
                            metadata={
                                "name": "vFCPST",
                                "type": "Element",
                                "namespace": "http://www.portalfiscal.inf.br/nfe",
                                "white_space": "preserve",
                                "pattern": r"^(?:0|0\.[0-9]{2}|[1-9]{1}[0-9]{0,12}(\.[0-9]{2})?)$",
                            },
                        )
                        v_icmsstdeson: str | None = field(
                            default=None,
                            metadata={
                                "name": "vICMSSTDeson",
                                "type": "Element",
                                "namespace": "http://www.portalfiscal.inf.br/nfe",
                                "white_space": "preserve",
                                "pattern": r"^(?:0|0\.[0-9]{2}|[1-9]{1}[0-9]{0,12}(\.[0-9]{2})?)$",
                            },
                        )
                        mot_des_icmsst: ICMS10motDesICMSST | None = field(
                            default=None,
                            metadata={
                                "name": "motDesICMSST",
                                "type": "Element",
                                "namespace": "http://www.portalfiscal.inf.br/nfe",
                                "white_space": "preserve",
                            },
                        )

                    @dataclass(kw_only=True)
                    class ICMS15:
                        """
                        :ivar orig: origem da mercadoria
                        :ivar cst: Tributação pelo ICMS 15= Tributação
                            monofásica própria e com responsabilidade
                            pela retenção sobre combustíveis;
                        :ivar q_bcmono: Quantidade tributada.
                        :ivar ad_rem_icms: Alíquota ad rem do imposto.
                        :ivar v_icmsmono: Valor do ICMS próprio
                        :ivar q_bcmono_reten: Quantidade tributada
                            sujeita a retenção.
                        :ivar ad_rem_icmsreten: Alíquota ad rem do
                            imposto com retenção.
                        :ivar v_icmsmono_reten: Valor do ICMS com
                            retenção
                        :ivar p_red_ad_rem: Percentual de redução do
                            valor da alíquota ad rem do ICMS.
                        :ivar mot_red_ad_rem: Motivo da redução do adrem
                            1= Transporte coletivo de passageiros;
                            9=Outros;
                        """

                        orig: Torig = field(
                            metadata={
                                "type": "Element",
                                "namespace": "http://www.portalfiscal.inf.br/nfe",
                            }
                        )
                        cst: ICMS15CST = field(
                            metadata={
                                "name": "CST",
                                "type": "Element",
                                "namespace": "http://www.portalfiscal.inf.br/nfe",
                                "white_space": "preserve",
                            }
                        )
                        q_bcmono: str | None = field(
                            default=None,
                            metadata={
                                "name": "qBCMono",
                                "type": "Element",
                                "namespace": "http://www.portalfiscal.inf.br/nfe",
                                "white_space": "preserve",
                                "pattern": r"^(?:0|0\.[0-9]{1,4}|[1-9]{1}[0-9]{0,10}|[1-9]{1}[0-9]{0,10}(\.[0-9]{1,4})?)$",
                            },
                        )
                        ad_rem_icms: str = field(
                            metadata={
                                "name": "adRemICMS",
                                "type": "Element",
                                "namespace": "http://www.portalfiscal.inf.br/nfe",
                                "white_space": "preserve",
                                "pattern": r"^(?:0|0\.[0-9]{2,4}|[1-9]{1}[0-9]{0,2}(\.[0-9]{2,4})?)$",
                            }
                        )
                        v_icmsmono: str = field(
                            metadata={
                                "name": "vICMSMono",
                                "type": "Element",
                                "namespace": "http://www.portalfiscal.inf.br/nfe",
                                "white_space": "preserve",
                                "pattern": r"^(?:0|0\.[0-9]{2}|[1-9]{1}[0-9]{0,12}(\.[0-9]{2})?)$",
                            }
                        )
                        q_bcmono_reten: str | None = field(
                            default=None,
                            metadata={
                                "name": "qBCMonoReten",
                                "type": "Element",
                                "namespace": "http://www.portalfiscal.inf.br/nfe",
                                "white_space": "preserve",
                                "pattern": r"^(?:0|0\.[0-9]{1,4}|[1-9]{1}[0-9]{0,10}|[1-9]{1}[0-9]{0,10}(\.[0-9]{1,4})?)$",
                            },
                        )
                        ad_rem_icmsreten: str = field(
                            metadata={
                                "name": "adRemICMSReten",
                                "type": "Element",
                                "namespace": "http://www.portalfiscal.inf.br/nfe",
                                "white_space": "preserve",
                                "pattern": r"^(?:0|0\.[0-9]{2,4}|[1-9]{1}[0-9]{0,2}(\.[0-9]{2,4})?)$",
                            }
                        )
                        v_icmsmono_reten: str = field(
                            metadata={
                                "name": "vICMSMonoReten",
                                "type": "Element",
                                "namespace": "http://www.portalfiscal.inf.br/nfe",
                                "white_space": "preserve",
                                "pattern": r"^(?:0|0\.[0-9]{2}|[1-9]{1}[0-9]{0,12}(\.[0-9]{2})?)$",
                            }
                        )
                        p_red_ad_rem: str | None = field(
                            default=None,
                            metadata={
                                "name": "pRedAdRem",
                                "type": "Element",
                                "namespace": "http://www.portalfiscal.inf.br/nfe",
                                "white_space": "preserve",
                                "pattern": r"^(?:0(\.[0-9]{2})?|100(\.00)?|[1-9]{1}[0-9]{0,1}(\.[0-9]{2})?)$",
                            },
                        )
                        mot_red_ad_rem: ICMS15motRedAdRem | None = field(
                            default=None,
                            metadata={
                                "name": "motRedAdRem",
                                "type": "Element",
                                "namespace": "http://www.portalfiscal.inf.br/nfe",
                                "white_space": "preserve",
                            },
                        )

                    @dataclass(kw_only=True)
                    class ICMS20:
                        """
                        :ivar orig: origem da mercadoria: 0 - Nacional 1
                            - Estrangeira - Importação direta 2 -
                            Estrangeira - Adquirida no mercado interno
                        :ivar cst: Tributação pelo ICMS 20 - Com redução
                            de base de cálculo
                        :ivar mod_bc: Modalidade de determinação da BC
                            do ICMS: 0 - Margem Valor Agregado (%); 1 -
                            Pauta (valor); 2 - Preço Tabelado Máximo
                            (valor); 3 - Valor da Operação.
                        :ivar p_red_bc: Percentual de redução da BC
                        :ivar v_bc: Valor da BC do ICMS
                        :ivar p_icms: Alíquota do ICMS
                        :ivar v_icms: Valor do ICMS
                        :ivar v_bcfcp: Valor da Base de cálculo do FCP.
                        :ivar p_fcp: Percentual de ICMS relativo ao
                            Fundo de Combate à Pobreza (FCP).
                        :ivar v_fcp: Valor do ICMS relativo ao Fundo de
                            Combate à Pobreza (FCP).
                        :ivar v_icmsdeson: Valor do ICMS de desoneração
                        :ivar mot_des_icms: Motivo da desoneração do
                            ICMS:3-Uso na agropecuária;9-Outros;
                            10=Deficiente Condutor (Convênio ICMS
                            38/12); 11=Deficiente Não Condutor (Convênio
                            ICMS 38/12);  12-Fomento agropecuário
                        :ivar ind_deduz_deson: Indica se o valor do ICMS
                            desonerado (vICMSDeson) deduz do valor do
                            item (vProd): 0=Valor do ICMS desonerado
                            (vICMSDeson) não deduz do valor do item
                            (vProd) / total da NF-e; 1=Valor do ICMS
                            desonerado (vICMSDeson) deduz do valor do
                            item (vProd) / total da NF-e.
                        """

                        orig: Torig = field(
                            metadata={
                                "type": "Element",
                                "namespace": "http://www.portalfiscal.inf.br/nfe",
                            }
                        )
                        cst: ICMS20CST = field(
                            metadata={
                                "name": "CST",
                                "type": "Element",
                                "namespace": "http://www.portalfiscal.inf.br/nfe",
                                "white_space": "preserve",
                            }
                        )
                        mod_bc: ICMS20modBC = field(
                            metadata={
                                "name": "modBC",
                                "type": "Element",
                                "namespace": "http://www.portalfiscal.inf.br/nfe",
                                "white_space": "preserve",
                            }
                        )
                        p_red_bc: str = field(
                            metadata={
                                "name": "pRedBC",
                                "type": "Element",
                                "namespace": "http://www.portalfiscal.inf.br/nfe",
                                "white_space": "preserve",
                                "pattern": r"^(?:0|0\.[0-9]{2,4}|[1-9]{1}[0-9]{0,2}(\.[0-9]{2,4})?)$",
                            }
                        )
                        v_bc: str = field(
                            metadata={
                                "name": "vBC",
                                "type": "Element",
                                "namespace": "http://www.portalfiscal.inf.br/nfe",
                                "white_space": "preserve",
                                "pattern": r"^(?:0|0\.[0-9]{2}|[1-9]{1}[0-9]{0,12}(\.[0-9]{2})?)$",
                            }
                        )
                        p_icms: str = field(
                            metadata={
                                "name": "pICMS",
                                "type": "Element",
                                "namespace": "http://www.portalfiscal.inf.br/nfe",
                                "white_space": "preserve",
                                "pattern": r"^(?:0|0\.[0-9]{2,4}|[1-9]{1}[0-9]{0,2}(\.[0-9]{2,4})?)$",
                            }
                        )
                        v_icms: str = field(
                            metadata={
                                "name": "vICMS",
                                "type": "Element",
                                "namespace": "http://www.portalfiscal.inf.br/nfe",
                                "white_space": "preserve",
                                "pattern": r"^(?:0|0\.[0-9]{2}|[1-9]{1}[0-9]{0,12}(\.[0-9]{2})?)$",
                            }
                        )
                        v_bcfcp: str | None = field(
                            default=None,
                            metadata={
                                "name": "vBCFCP",
                                "type": "Element",
                                "namespace": "http://www.portalfiscal.inf.br/nfe",
                                "white_space": "preserve",
                                "pattern": r"^(?:0|0\.[0-9]{2}|[1-9]{1}[0-9]{0,12}(\.[0-9]{2})?)$",
                            },
                        )
                        p_fcp: str | None = field(
                            default=None,
                            metadata={
                                "name": "pFCP",
                                "type": "Element",
                                "namespace": "http://www.portalfiscal.inf.br/nfe",
                                "white_space": "preserve",
                                "pattern": r"^(?:0\.[0-9]{2,4}|[1-9]{1}[0-9]{0,2}(\.[0-9]{2,4})?)$",
                            },
                        )
                        v_fcp: str | None = field(
                            default=None,
                            metadata={
                                "name": "vFCP",
                                "type": "Element",
                                "namespace": "http://www.portalfiscal.inf.br/nfe",
                                "white_space": "preserve",
                                "pattern": r"^(?:0|0\.[0-9]{2}|[1-9]{1}[0-9]{0,12}(\.[0-9]{2})?)$",
                            },
                        )
                        v_icmsdeson: str | None = field(
                            default=None,
                            metadata={
                                "name": "vICMSDeson",
                                "type": "Element",
                                "namespace": "http://www.portalfiscal.inf.br/nfe",
                                "white_space": "preserve",
                                "pattern": r"^(?:0|0\.[0-9]{2}|[1-9]{1}[0-9]{0,12}(\.[0-9]{2})?)$",
                            },
                        )
                        mot_des_icms: ICMS20motDesICMS | None = field(
                            default=None,
                            metadata={
                                "name": "motDesICMS",
                                "type": "Element",
                                "namespace": "http://www.portalfiscal.inf.br/nfe",
                                "white_space": "preserve",
                            },
                        )
                        ind_deduz_deson: ICMS20indDeduzDeson | None = field(
                            default=None,
                            metadata={
                                "name": "indDeduzDeson",
                                "type": "Element",
                                "namespace": "http://www.portalfiscal.inf.br/nfe",
                                "white_space": "preserve",
                            },
                        )

                    @dataclass(kw_only=True)
                    class ICMS30:
                        """
                        :ivar orig: origem da mercadoria: 0 - Nacional 1
                            - Estrangeira - Importação direta 2 -
                            Estrangeira - Adquirida no mercado interno
                        :ivar cst: Tributação pelo ICMS 30 - Isenta ou
                            não tributada e com cobrança do ICMS por
                            substituição tributária
                        :ivar mod_bcst: Modalidade de determinação da BC
                            do ICMS ST: 0 – Preço tabelado ou máximo
                            sugerido; 1 - Lista Negativa (valor); 2 -
                            Lista Positiva (valor); 3 - Lista Neutra
                            (valor); 4 - Margem Valor Agregado (%); 5 -
                            Pauta (valor). 6 - Valor da Operação
                        :ivar p_mvast: Percentual da Margem de Valor
                            Adicionado ICMS ST
                        :ivar p_red_bcst: Percentual de redução da BC
                            ICMS ST
                        :ivar v_bcst: Valor da BC do ICMS ST
                        :ivar p_icmsst: Alíquota do ICMS ST
                        :ivar v_icmsst: Valor do ICMS ST
                        :ivar v_bcfcpst: Valor da Base de cálculo do
                            FCP.
                        :ivar p_fcpst: Percentual de FCP retido por
                            substituição tributária.
                        :ivar v_fcpst: Valor do FCP retido por
                            substituição tributária.
                        :ivar v_icmsdeson: Valor do ICMS de desoneração
                        :ivar mot_des_icms: Motivo da desoneração do
                            ICMS:6-Utilitários Motocicleta AÁrea
                            Livre;7-SUFRAMA;9-Outros
                        :ivar ind_deduz_deson: Indica se o valor do ICMS
                            desonerado (vICMSDeson) deduz do valor do
                            item (vProd): 0=Valor do ICMS desonerado
                            (vICMSDeson) não deduz do valor do item
                            (vProd) / total da NF-e; 1=Valor do ICMS
                            desonerado (vICMSDeson) deduz do valor do
                            item (vProd) / total da NF-e.
                        """

                        orig: Torig = field(
                            metadata={
                                "type": "Element",
                                "namespace": "http://www.portalfiscal.inf.br/nfe",
                            }
                        )
                        cst: ICMS30CST = field(
                            metadata={
                                "name": "CST",
                                "type": "Element",
                                "namespace": "http://www.portalfiscal.inf.br/nfe",
                                "white_space": "preserve",
                            }
                        )
                        mod_bcst: ICMS30modBCST = field(
                            metadata={
                                "name": "modBCST",
                                "type": "Element",
                                "namespace": "http://www.portalfiscal.inf.br/nfe",
                                "white_space": "preserve",
                            }
                        )
                        p_mvast: str | None = field(
                            default=None,
                            metadata={
                                "name": "pMVAST",
                                "type": "Element",
                                "namespace": "http://www.portalfiscal.inf.br/nfe",
                                "white_space": "preserve",
                                "pattern": r"^(?:0\.[0-9]{2,4}|[1-9]{1}[0-9]{0,2}(\.[0-9]{2,4})?)$",
                            },
                        )
                        p_red_bcst: str | None = field(
                            default=None,
                            metadata={
                                "name": "pRedBCST",
                                "type": "Element",
                                "namespace": "http://www.portalfiscal.inf.br/nfe",
                                "white_space": "preserve",
                                "pattern": r"^(?:0\.[0-9]{2,4}|[1-9]{1}[0-9]{0,2}(\.[0-9]{2,4})?)$",
                            },
                        )
                        v_bcst: str = field(
                            metadata={
                                "name": "vBCST",
                                "type": "Element",
                                "namespace": "http://www.portalfiscal.inf.br/nfe",
                                "white_space": "preserve",
                                "pattern": r"^(?:0|0\.[0-9]{2}|[1-9]{1}[0-9]{0,12}(\.[0-9]{2})?)$",
                            }
                        )
                        p_icmsst: str = field(
                            metadata={
                                "name": "pICMSST",
                                "type": "Element",
                                "namespace": "http://www.portalfiscal.inf.br/nfe",
                                "white_space": "preserve",
                                "pattern": r"^(?:0|0\.[0-9]{2,4}|[1-9]{1}[0-9]{0,2}(\.[0-9]{2,4})?)$",
                            }
                        )
                        v_icmsst: str = field(
                            metadata={
                                "name": "vICMSST",
                                "type": "Element",
                                "namespace": "http://www.portalfiscal.inf.br/nfe",
                                "white_space": "preserve",
                                "pattern": r"^(?:0|0\.[0-9]{2}|[1-9]{1}[0-9]{0,12}(\.[0-9]{2})?)$",
                            }
                        )
                        v_bcfcpst: str | None = field(
                            default=None,
                            metadata={
                                "name": "vBCFCPST",
                                "type": "Element",
                                "namespace": "http://www.portalfiscal.inf.br/nfe",
                                "white_space": "preserve",
                                "pattern": r"^(?:0|0\.[0-9]{2}|[1-9]{1}[0-9]{0,12}(\.[0-9]{2})?)$",
                            },
                        )
                        p_fcpst: str | None = field(
                            default=None,
                            metadata={
                                "name": "pFCPST",
                                "type": "Element",
                                "namespace": "http://www.portalfiscal.inf.br/nfe",
                                "white_space": "preserve",
                                "pattern": r"^(?:0\.[0-9]{2,4}|[1-9]{1}[0-9]{0,2}(\.[0-9]{2,4})?)$",
                            },
                        )
                        v_fcpst: str | None = field(
                            default=None,
                            metadata={
                                "name": "vFCPST",
                                "type": "Element",
                                "namespace": "http://www.portalfiscal.inf.br/nfe",
                                "white_space": "preserve",
                                "pattern": r"^(?:0|0\.[0-9]{2}|[1-9]{1}[0-9]{0,12}(\.[0-9]{2})?)$",
                            },
                        )
                        v_icmsdeson: str | None = field(
                            default=None,
                            metadata={
                                "name": "vICMSDeson",
                                "type": "Element",
                                "namespace": "http://www.portalfiscal.inf.br/nfe",
                                "white_space": "preserve",
                                "pattern": r"^(?:0|0\.[0-9]{2}|[1-9]{1}[0-9]{0,12}(\.[0-9]{2})?)$",
                            },
                        )
                        mot_des_icms: ICMS30motDesICMS | None = field(
                            default=None,
                            metadata={
                                "name": "motDesICMS",
                                "type": "Element",
                                "namespace": "http://www.portalfiscal.inf.br/nfe",
                                "white_space": "preserve",
                            },
                        )
                        ind_deduz_deson: ICMS30indDeduzDeson | None = field(
                            default=None,
                            metadata={
                                "name": "indDeduzDeson",
                                "type": "Element",
                                "namespace": "http://www.portalfiscal.inf.br/nfe",
                                "white_space": "preserve",
                            },
                        )

                    @dataclass(kw_only=True)
                    class ICMS40:
                        """
                        :ivar orig: origem da mercadoria: 0 - Nacional 1
                            - Estrangeira - Importação direta 2 -
                            Estrangeira - Adquirida no mercado interno
                        :ivar cst: Tributação pelo ICMS 40 - Isenta 41 -
                            Não tributada 50 - Suspensão 51 -
                            Diferimento
                        :ivar v_icmsdeson: O valor do ICMS será
                            informado apenas nas operações com veículos
                            beneficiados com a desoneração condicional
                            do ICMS.
                        :ivar mot_des_icms: Este campo será preenchido
                            quando o campo anterior estiver preenchido.
                            Informar o motivo da desoneração: 1 – Táxi;
                            3 – Produtor Agropecuário; 4 –
                            Frotista/Locadora; 5 – Diplomático/Consular;
                            6 – Utilitários e Motocicletas da Amazônia
                            Ocidental e Áreas de Livre Comércio
                            (Resolução 714/88 e 790/94 – CONTRAN e suas
                            alterações); 7 – SUFRAMA; 8 - Venda a órgão
                            Público; 9 – Outros 10- Deficiente Condutor
                            11- Deficiente não condutor 16 - Olimpíadas
                            Rio 2016 90 - Solicitado pelo Fisco
                        :ivar ind_deduz_deson: Indica se o valor do ICMS
                            desonerado (vICMSDeson) deduz do valor do
                            item (vProd): 0=Valor do ICMS desonerado
                            (vICMSDeson) não deduz do valor do item
                            (vProd) / total da NF-e; 1=Valor do ICMS
                            desonerado (vICMSDeson) deduz do valor do
                            item (vProd) / total da NF-e.
                        """

                        orig: Torig = field(
                            metadata={
                                "type": "Element",
                                "namespace": "http://www.portalfiscal.inf.br/nfe",
                            }
                        )
                        cst: ICMS40CST = field(
                            metadata={
                                "name": "CST",
                                "type": "Element",
                                "namespace": "http://www.portalfiscal.inf.br/nfe",
                                "white_space": "preserve",
                            }
                        )
                        v_icmsdeson: str | None = field(
                            default=None,
                            metadata={
                                "name": "vICMSDeson",
                                "type": "Element",
                                "namespace": "http://www.portalfiscal.inf.br/nfe",
                                "white_space": "preserve",
                                "pattern": r"^(?:0|0\.[0-9]{2}|[1-9]{1}[0-9]{0,12}(\.[0-9]{2})?)$",
                            },
                        )
                        mot_des_icms: ICMS40motDesICMS | None = field(
                            default=None,
                            metadata={
                                "name": "motDesICMS",
                                "type": "Element",
                                "namespace": "http://www.portalfiscal.inf.br/nfe",
                                "white_space": "preserve",
                            },
                        )
                        ind_deduz_deson: ICMS40indDeduzDeson | None = field(
                            default=None,
                            metadata={
                                "name": "indDeduzDeson",
                                "type": "Element",
                                "namespace": "http://www.portalfiscal.inf.br/nfe",
                                "white_space": "preserve",
                            },
                        )

                    @dataclass(kw_only=True)
                    class ICMS51:
                        """
                        :ivar orig: origem da mercadoria: 0 - Nacional 1
                            - Estrangeira - Importação direta 2 -
                            Estrangeira - Adquirida no mercado interno
                        :ivar cst: Tributação pelo ICMS 51 - Tributação
                            com Diferimento
                        :ivar mod_bc: Modalidade de determinação da BC
                            do ICMS: 0 - Margem Valor Agregado (%); 1 -
                            Pauta (valor); 2 - Preço Tabelado Máximo
                            (valor); 3 - Valor da Operação.
                        :ivar p_red_bc: Percentual de redução da BC
                        :ivar c_benef_rbc: Código de Benefício Fiscal na
                            UF aplicado ao item quando houver RBC.
                        :ivar v_bc: Valor da BC do ICMS
                        :ivar p_icms: Alíquota do imposto
                        :ivar v_icmsop: Valor do ICMS da Operação
                        :ivar p_dif: Percentual do diferemento
                        :ivar v_icmsdif: Valor do ICMS da diferido
                        :ivar v_icms: Valor do ICMS
                        :ivar v_bcfcp: Valor da Base de cálculo do FCP.
                        :ivar p_fcp: Percentual de ICMS relativo ao
                            Fundo de Combate à Pobreza (FCP).
                        :ivar v_fcp: Valor do ICMS relativo ao Fundo de
                            Combate à Pobreza (FCP).
                        :ivar p_fcpdif: Percentual do diferimento do
                            ICMS relativo ao Fundo de Combate à Pobreza
                            (FCP).
                        :ivar v_fcpdif: Valor do ICMS relativo ao Fundo
                            de Combate à Pobreza (FCP) diferido.
                        :ivar v_fcpefet: Valor efetivo do ICMS relativo
                            ao Fundo de Combate à Pobreza (FCP).
                        """

                        orig: Torig = field(
                            metadata={
                                "type": "Element",
                                "namespace": "http://www.portalfiscal.inf.br/nfe",
                            }
                        )
                        cst: ICMS51CST = field(
                            metadata={
                                "name": "CST",
                                "type": "Element",
                                "namespace": "http://www.portalfiscal.inf.br/nfe",
                                "white_space": "preserve",
                            }
                        )
                        mod_bc: ICMS51modBC | None = field(
                            default=None,
                            metadata={
                                "name": "modBC",
                                "type": "Element",
                                "namespace": "http://www.portalfiscal.inf.br/nfe",
                                "white_space": "preserve",
                            },
                        )
                        p_red_bc: str | None = field(
                            default=None,
                            metadata={
                                "name": "pRedBC",
                                "type": "Element",
                                "namespace": "http://www.portalfiscal.inf.br/nfe",
                                "white_space": "preserve",
                                "pattern": r"^(?:0|0\.[0-9]{2,4}|[1-9]{1}[0-9]{0,2}(\.[0-9]{2,4})?)$",
                            },
                        )
                        c_benef_rbc: str | None = field(
                            default=None,
                            metadata={
                                "name": "cBenefRBC",
                                "type": "Element",
                                "namespace": "http://www.portalfiscal.inf.br/nfe",
                                "white_space": "preserve",
                                "pattern": r"^(?:[!-ÿ]{8}|[!-ÿ]{10})$",
                            },
                        )
                        v_bc: str | None = field(
                            default=None,
                            metadata={
                                "name": "vBC",
                                "type": "Element",
                                "namespace": "http://www.portalfiscal.inf.br/nfe",
                                "white_space": "preserve",
                                "pattern": r"^(?:0|0\.[0-9]{2}|[1-9]{1}[0-9]{0,12}(\.[0-9]{2})?)$",
                            },
                        )
                        p_icms: str | None = field(
                            default=None,
                            metadata={
                                "name": "pICMS",
                                "type": "Element",
                                "namespace": "http://www.portalfiscal.inf.br/nfe",
                                "white_space": "preserve",
                                "pattern": r"^(?:0|0\.[0-9]{2,4}|[1-9]{1}[0-9]{0,2}(\.[0-9]{2,4})?)$",
                            },
                        )
                        v_icmsop: str | None = field(
                            default=None,
                            metadata={
                                "name": "vICMSOp",
                                "type": "Element",
                                "namespace": "http://www.portalfiscal.inf.br/nfe",
                                "white_space": "preserve",
                                "pattern": r"^(?:0|0\.[0-9]{2}|[1-9]{1}[0-9]{0,12}(\.[0-9]{2})?)$",
                            },
                        )
                        p_dif: str | None = field(
                            default=None,
                            metadata={
                                "name": "pDif",
                                "type": "Element",
                                "namespace": "http://www.portalfiscal.inf.br/nfe",
                                "white_space": "preserve",
                                "pattern": r"^(?:0(\.[0-9]{2,4})?|[1-9]{1}[0-9]{0,1}(\.[0-9]{2,4})?|100(\.0{2,4})?)$",
                            },
                        )
                        v_icmsdif: str | None = field(
                            default=None,
                            metadata={
                                "name": "vICMSDif",
                                "type": "Element",
                                "namespace": "http://www.portalfiscal.inf.br/nfe",
                                "white_space": "preserve",
                                "pattern": r"^(?:0|0\.[0-9]{2}|[1-9]{1}[0-9]{0,12}(\.[0-9]{2})?)$",
                            },
                        )
                        v_icms: str | None = field(
                            default=None,
                            metadata={
                                "name": "vICMS",
                                "type": "Element",
                                "namespace": "http://www.portalfiscal.inf.br/nfe",
                                "white_space": "preserve",
                                "pattern": r"^(?:0|0\.[0-9]{2}|[1-9]{1}[0-9]{0,12}(\.[0-9]{2})?)$",
                            },
                        )
                        v_bcfcp: str | None = field(
                            default=None,
                            metadata={
                                "name": "vBCFCP",
                                "type": "Element",
                                "namespace": "http://www.portalfiscal.inf.br/nfe",
                                "white_space": "preserve",
                                "pattern": r"^(?:0|0\.[0-9]{2}|[1-9]{1}[0-9]{0,12}(\.[0-9]{2})?)$",
                            },
                        )
                        p_fcp: str | None = field(
                            default=None,
                            metadata={
                                "name": "pFCP",
                                "type": "Element",
                                "namespace": "http://www.portalfiscal.inf.br/nfe",
                                "white_space": "preserve",
                                "pattern": r"^(?:0\.[0-9]{2,4}|[1-9]{1}[0-9]{0,2}(\.[0-9]{2,4})?)$",
                            },
                        )
                        v_fcp: str | None = field(
                            default=None,
                            metadata={
                                "name": "vFCP",
                                "type": "Element",
                                "namespace": "http://www.portalfiscal.inf.br/nfe",
                                "white_space": "preserve",
                                "pattern": r"^(?:0|0\.[0-9]{2}|[1-9]{1}[0-9]{0,12}(\.[0-9]{2})?)$",
                            },
                        )
                        p_fcpdif: str | None = field(
                            default=None,
                            metadata={
                                "name": "pFCPDif",
                                "type": "Element",
                                "namespace": "http://www.portalfiscal.inf.br/nfe",
                                "white_space": "preserve",
                                "pattern": r"^(?:0\.[0-9]{2,4}|[1-9]{1}[0-9]{0,2}(\.[0-9]{2,4})?)$",
                            },
                        )
                        v_fcpdif: str | None = field(
                            default=None,
                            metadata={
                                "name": "vFCPDif",
                                "type": "Element",
                                "namespace": "http://www.portalfiscal.inf.br/nfe",
                                "white_space": "preserve",
                                "pattern": r"^(?:0|0\.[0-9]{2}|[1-9]{1}[0-9]{0,12}(\.[0-9]{2})?)$",
                            },
                        )
                        v_fcpefet: str | None = field(
                            default=None,
                            metadata={
                                "name": "vFCPEfet",
                                "type": "Element",
                                "namespace": "http://www.portalfiscal.inf.br/nfe",
                                "white_space": "preserve",
                                "pattern": r"^(?:0|0\.[0-9]{2}|[1-9]{1}[0-9]{0,12}(\.[0-9]{2})?)$",
                            },
                        )

                    @dataclass(kw_only=True)
                    class ICMS53:
                        """
                        :ivar orig: origem da mercadoria
                        :ivar cst: Tributação pelo ICMS 53= Tributação
                            monofásica sobre combustíveis com
                            recolhimento diferido;
                        :ivar q_bcmono: Quantidade tributada.
                        :ivar ad_rem_icms: Alíquota ad rem do imposto.
                        :ivar v_icmsmono_op: Valor do ICMS da operação
                        :ivar p_dif: Percentual do diferemento
                        :ivar v_icmsmono_dif: Valor do ICMS diferido
                        :ivar v_icmsmono: Valor do ICMS próprio devido
                        :ivar q_bcmono_dif: Quantidade tributada
                            diferida.
                        :ivar ad_rem_icmsdif: Alíquota ad rem do imposto
                            diferido
                        """

                        orig: Torig = field(
                            metadata={
                                "type": "Element",
                                "namespace": "http://www.portalfiscal.inf.br/nfe",
                            }
                        )
                        cst: ICMS53CST = field(
                            metadata={
                                "name": "CST",
                                "type": "Element",
                                "namespace": "http://www.portalfiscal.inf.br/nfe",
                                "white_space": "preserve",
                            }
                        )
                        q_bcmono: str | None = field(
                            default=None,
                            metadata={
                                "name": "qBCMono",
                                "type": "Element",
                                "namespace": "http://www.portalfiscal.inf.br/nfe",
                                "white_space": "preserve",
                                "pattern": r"^(?:0|0\.[0-9]{1,4}|[1-9]{1}[0-9]{0,10}|[1-9]{1}[0-9]{0,10}(\.[0-9]{1,4})?)$",
                            },
                        )
                        ad_rem_icms: str | None = field(
                            default=None,
                            metadata={
                                "name": "adRemICMS",
                                "type": "Element",
                                "namespace": "http://www.portalfiscal.inf.br/nfe",
                                "white_space": "preserve",
                                "pattern": r"^(?:0|0\.[0-9]{2,4}|[1-9]{1}[0-9]{0,2}(\.[0-9]{2,4})?)$",
                            },
                        )
                        v_icmsmono_op: str | None = field(
                            default=None,
                            metadata={
                                "name": "vICMSMonoOp",
                                "type": "Element",
                                "namespace": "http://www.portalfiscal.inf.br/nfe",
                                "white_space": "preserve",
                                "pattern": r"^(?:0|0\.[0-9]{2}|[1-9]{1}[0-9]{0,12}(\.[0-9]{2})?)$",
                            },
                        )
                        p_dif: str | None = field(
                            default=None,
                            metadata={
                                "name": "pDif",
                                "type": "Element",
                                "namespace": "http://www.portalfiscal.inf.br/nfe",
                                "white_space": "preserve",
                                "pattern": r"^(?:0(\.[0-9]{2,4})?|[1-9]{1}[0-9]{0,1}(\.[0-9]{2,4})?|100(\.0{2,4})?)$",
                            },
                        )
                        v_icmsmono_dif: str | None = field(
                            default=None,
                            metadata={
                                "name": "vICMSMonoDif",
                                "type": "Element",
                                "namespace": "http://www.portalfiscal.inf.br/nfe",
                                "white_space": "preserve",
                                "pattern": r"^(?:0|0\.[0-9]{2}|[1-9]{1}[0-9]{0,12}(\.[0-9]{2})?)$",
                            },
                        )
                        v_icmsmono: str | None = field(
                            default=None,
                            metadata={
                                "name": "vICMSMono",
                                "type": "Element",
                                "namespace": "http://www.portalfiscal.inf.br/nfe",
                                "white_space": "preserve",
                                "pattern": r"^(?:0|0\.[0-9]{2}|[1-9]{1}[0-9]{0,12}(\.[0-9]{2})?)$",
                            },
                        )
                        q_bcmono_dif: str | None = field(
                            default=None,
                            metadata={
                                "name": "qBCMonoDif",
                                "type": "Element",
                                "namespace": "http://www.portalfiscal.inf.br/nfe",
                                "white_space": "preserve",
                                "pattern": r"^(?:0|0\.[0-9]{1,4}|[1-9]{1}[0-9]{0,10}|[1-9]{1}[0-9]{0,10}(\.[0-9]{1,4})?)$",
                            },
                        )
                        ad_rem_icmsdif: str | None = field(
                            default=None,
                            metadata={
                                "name": "adRemICMSDif",
                                "type": "Element",
                                "namespace": "http://www.portalfiscal.inf.br/nfe",
                                "white_space": "preserve",
                                "pattern": r"^(?:0|0\.[0-9]{2,4}|[1-9]{1}[0-9]{0,2}(\.[0-9]{2,4})?)$",
                            },
                        )

                    @dataclass(kw_only=True)
                    class ICMS60:
                        """
                        :ivar orig: origem da mercadoria: 0 - Nacional 1
                            - Estrangeira - Importação direta 2 -
                            Estrangeira - Adquirida no mercado interno
                        :ivar cst: Tributação pelo ICMS 60 - ICMS
                            cobrado anteriormente por substituição
                            tributária
                        :ivar v_bcstret: Valor da BC do ICMS ST retido
                            anteriormente
                        :ivar p_st: Aliquota suportada pelo consumidor
                            final.
                        :ivar v_icmssubstituto: Valor do ICMS Próprio do
                            Substituto cobrado em operação anterior
                        :ivar v_icmsstret: Valor do ICMS ST retido
                            anteriormente
                        :ivar v_bcfcpstret: Valor da Base de cálculo do
                            FCP retido anteriormente por ST.
                        :ivar p_fcpstret: Percentual de FCP retido
                            anteriormente por substituição tributária.
                        :ivar v_fcpstret: Valor do FCP retido por
                            substituição tributária.
                        :ivar p_red_bcefet: Percentual de redução da
                            base de cálculo efetiva.
                        :ivar v_bcefet: Valor da base de cálculo
                            efetiva.
                        :ivar p_icmsefet: Alíquota do ICMS efetiva.
                        :ivar v_icmsefet: Valor do ICMS efetivo.
                        """

                        orig: Torig = field(
                            metadata={
                                "type": "Element",
                                "namespace": "http://www.portalfiscal.inf.br/nfe",
                            }
                        )
                        cst: ICMS60CST = field(
                            metadata={
                                "name": "CST",
                                "type": "Element",
                                "namespace": "http://www.portalfiscal.inf.br/nfe",
                                "white_space": "preserve",
                            }
                        )
                        v_bcstret: str | None = field(
                            default=None,
                            metadata={
                                "name": "vBCSTRet",
                                "type": "Element",
                                "namespace": "http://www.portalfiscal.inf.br/nfe",
                                "white_space": "preserve",
                                "pattern": r"^(?:0|0\.[0-9]{2}|[1-9]{1}[0-9]{0,12}(\.[0-9]{2})?)$",
                            },
                        )
                        p_st: str | None = field(
                            default=None,
                            metadata={
                                "name": "pST",
                                "type": "Element",
                                "namespace": "http://www.portalfiscal.inf.br/nfe",
                                "white_space": "preserve",
                                "pattern": r"^(?:0\.[0-9]{2,4}|[1-9]{1}[0-9]{0,2}(\.[0-9]{2,4})?)$",
                            },
                        )
                        v_icmssubstituto: str | None = field(
                            default=None,
                            metadata={
                                "name": "vICMSSubstituto",
                                "type": "Element",
                                "namespace": "http://www.portalfiscal.inf.br/nfe",
                                "white_space": "preserve",
                                "pattern": r"^(?:0|0\.[0-9]{2}|[1-9]{1}[0-9]{0,12}(\.[0-9]{2})?)$",
                            },
                        )
                        v_icmsstret: str | None = field(
                            default=None,
                            metadata={
                                "name": "vICMSSTRet",
                                "type": "Element",
                                "namespace": "http://www.portalfiscal.inf.br/nfe",
                                "white_space": "preserve",
                                "pattern": r"^(?:0|0\.[0-9]{2}|[1-9]{1}[0-9]{0,12}(\.[0-9]{2})?)$",
                            },
                        )
                        v_bcfcpstret: str | None = field(
                            default=None,
                            metadata={
                                "name": "vBCFCPSTRet",
                                "type": "Element",
                                "namespace": "http://www.portalfiscal.inf.br/nfe",
                                "white_space": "preserve",
                                "pattern": r"^(?:0|0\.[0-9]{2}|[1-9]{1}[0-9]{0,12}(\.[0-9]{2})?)$",
                            },
                        )
                        p_fcpstret: str | None = field(
                            default=None,
                            metadata={
                                "name": "pFCPSTRet",
                                "type": "Element",
                                "namespace": "http://www.portalfiscal.inf.br/nfe",
                                "white_space": "preserve",
                                "pattern": r"^(?:0\.[0-9]{2,4}|[1-9]{1}[0-9]{0,2}(\.[0-9]{2,4})?)$",
                            },
                        )
                        v_fcpstret: str | None = field(
                            default=None,
                            metadata={
                                "name": "vFCPSTRet",
                                "type": "Element",
                                "namespace": "http://www.portalfiscal.inf.br/nfe",
                                "white_space": "preserve",
                                "pattern": r"^(?:0|0\.[0-9]{2}|[1-9]{1}[0-9]{0,12}(\.[0-9]{2})?)$",
                            },
                        )
                        p_red_bcefet: str | None = field(
                            default=None,
                            metadata={
                                "name": "pRedBCEfet",
                                "type": "Element",
                                "namespace": "http://www.portalfiscal.inf.br/nfe",
                                "white_space": "preserve",
                                "pattern": r"^(?:0\.[0-9]{2,4}|[1-9]{1}[0-9]{0,2}(\.[0-9]{2,4})?)$",
                            },
                        )
                        v_bcefet: str | None = field(
                            default=None,
                            metadata={
                                "name": "vBCEfet",
                                "type": "Element",
                                "namespace": "http://www.portalfiscal.inf.br/nfe",
                                "white_space": "preserve",
                                "pattern": r"^(?:0|0\.[0-9]{2}|[1-9]{1}[0-9]{0,12}(\.[0-9]{2})?)$",
                            },
                        )
                        p_icmsefet: str | None = field(
                            default=None,
                            metadata={
                                "name": "pICMSEfet",
                                "type": "Element",
                                "namespace": "http://www.portalfiscal.inf.br/nfe",
                                "white_space": "preserve",
                                "pattern": r"^(?:0\.[0-9]{2,4}|[1-9]{1}[0-9]{0,2}(\.[0-9]{2,4})?)$",
                            },
                        )
                        v_icmsefet: str | None = field(
                            default=None,
                            metadata={
                                "name": "vICMSEfet",
                                "type": "Element",
                                "namespace": "http://www.portalfiscal.inf.br/nfe",
                                "white_space": "preserve",
                                "pattern": r"^(?:0|0\.[0-9]{2}|[1-9]{1}[0-9]{0,12}(\.[0-9]{2})?)$",
                            },
                        )

                    @dataclass(kw_only=True)
                    class ICMS61:
                        """
                        :ivar orig: origem da mercadoria
                        :ivar cst: Tributação pelo ICMS 61= Tributação
                            monofásica sobre combustíveis cobrada
                            anteriormente
                        :ivar q_bcmono_ret: Quantidade tributada retida
                            anteriormente
                        :ivar ad_rem_icmsret: Alíquota ad rem do imposto
                            retido anteriormente
                        :ivar v_icmsmono_ret: Valor do ICMS retido
                            anteriormente
                        """

                        orig: Torig = field(
                            metadata={
                                "type": "Element",
                                "namespace": "http://www.portalfiscal.inf.br/nfe",
                            }
                        )
                        cst: ICMS61CST = field(
                            metadata={
                                "name": "CST",
                                "type": "Element",
                                "namespace": "http://www.portalfiscal.inf.br/nfe",
                                "white_space": "preserve",
                            }
                        )
                        q_bcmono_ret: str | None = field(
                            default=None,
                            metadata={
                                "name": "qBCMonoRet",
                                "type": "Element",
                                "namespace": "http://www.portalfiscal.inf.br/nfe",
                                "white_space": "preserve",
                                "pattern": r"^(?:0|0\.[0-9]{1,4}|[1-9]{1}[0-9]{0,10}|[1-9]{1}[0-9]{0,10}(\.[0-9]{1,4})?)$",
                            },
                        )
                        ad_rem_icmsret: str = field(
                            metadata={
                                "name": "adRemICMSRet",
                                "type": "Element",
                                "namespace": "http://www.portalfiscal.inf.br/nfe",
                                "white_space": "preserve",
                                "pattern": r"^(?:0|0\.[0-9]{2,4}|[1-9]{1}[0-9]{0,2}(\.[0-9]{2,4})?)$",
                            }
                        )
                        v_icmsmono_ret: str = field(
                            metadata={
                                "name": "vICMSMonoRet",
                                "type": "Element",
                                "namespace": "http://www.portalfiscal.inf.br/nfe",
                                "white_space": "preserve",
                                "pattern": r"^(?:0|0\.[0-9]{2}|[1-9]{1}[0-9]{0,12}(\.[0-9]{2})?)$",
                            }
                        )

                    @dataclass(kw_only=True)
                    class ICMS70:
                        """
                        :ivar orig: origem da mercadoria: 0 - Nacional 1
                            - Estrangeira - Importação direta 2 -
                            Estrangeira - Adquirida no mercado interno
                        :ivar cst: Tributação pelo ICMS 70 - Com redução
                            de base de cálculo e cobrança do ICMS por
                            substituição tributária
                        :ivar mod_bc: Modalidade de determinação da BC
                            do ICMS: 0 - Margem Valor Agregado (%); 1 -
                            Pauta (valor); 2 - Preço Tabelado Máximo
                            (valor); 3 - Valor da Operação.
                        :ivar p_red_bc: Percentual de redução da BC
                        :ivar v_bc: Valor da BC do ICMS
                        :ivar p_icms: Alíquota do ICMS
                        :ivar v_icms: Valor do ICMS
                        :ivar v_bcfcp: Valor da Base de cálculo do FCP.
                        :ivar p_fcp: Percentual de ICMS relativo ao
                            Fundo de Combate à Pobreza (FCP).
                        :ivar v_fcp: Valor do ICMS relativo ao Fundo de
                            Combate à Pobreza (FCP).
                        :ivar mod_bcst: Modalidade de determinação da BC
                            do ICMS ST: 0 – Preço tabelado ou máximo
                            sugerido; 1 - Lista Negativa (valor); 2 -
                            Lista Positiva (valor); 3 - Lista Neutra
                            (valor); 4 - Margem Valor Agregado (%); 5 -
                            Pauta (valor); 6 - Valor da Operação.
                        :ivar p_mvast: Percentual da Margem de Valor
                            Adicionado ICMS ST
                        :ivar p_red_bcst: Percentual de redução da BC
                            ICMS ST
                        :ivar v_bcst: Valor da BC do ICMS ST
                        :ivar p_icmsst: Alíquota do ICMS ST
                        :ivar v_icmsst: Valor do ICMS ST
                        :ivar v_bcfcpst: Valor da Base de cálculo do FCP
                            retido por substituição tributária.
                        :ivar p_fcpst: Percentual de FCP retido por
                            substituição tributária.
                        :ivar v_fcpst: Valor do FCP retido por
                            substituição tributária.
                        :ivar v_icmsdeson: Valor do ICMS de desoneração
                        :ivar mot_des_icms: Motivo da desoneração do
                            ICMS:3-Uso na
                            agropecuária;9-Outros;12-Fomento
                            agropecuário
                        :ivar ind_deduz_deson: Indica se o valor do ICMS
                            desonerado (vICMSDeson) deduz do valor do
                            item (vProd): 0=Valor do ICMS desonerado
                            (vICMSDeson) não deduz do valor do item
                            (vProd) / total da NF-e; 1=Valor do ICMS
                            desonerado (vICMSDeson) deduz do valor do
                            item (vProd) / total da NF-e.
                        :ivar v_icmsstdeson: Valor do ICMS-ST
                            desonerado.
                        :ivar mot_des_icmsst: Motivo da desoneração do
                            ICMS-ST: 3-Uso na agropecuária; 9-Outros;
                            12-Fomento agropecuário.
                        """

                        orig: Torig = field(
                            metadata={
                                "type": "Element",
                                "namespace": "http://www.portalfiscal.inf.br/nfe",
                            }
                        )
                        cst: ICMS70CST = field(
                            metadata={
                                "name": "CST",
                                "type": "Element",
                                "namespace": "http://www.portalfiscal.inf.br/nfe",
                                "white_space": "preserve",
                            }
                        )
                        mod_bc: ICMS70modBC = field(
                            metadata={
                                "name": "modBC",
                                "type": "Element",
                                "namespace": "http://www.portalfiscal.inf.br/nfe",
                                "white_space": "preserve",
                            }
                        )
                        p_red_bc: str = field(
                            metadata={
                                "name": "pRedBC",
                                "type": "Element",
                                "namespace": "http://www.portalfiscal.inf.br/nfe",
                                "white_space": "preserve",
                                "pattern": r"^(?:0|0\.[0-9]{2,4}|[1-9]{1}[0-9]{0,2}(\.[0-9]{2,4})?)$",
                            }
                        )
                        v_bc: str = field(
                            metadata={
                                "name": "vBC",
                                "type": "Element",
                                "namespace": "http://www.portalfiscal.inf.br/nfe",
                                "white_space": "preserve",
                                "pattern": r"^(?:0|0\.[0-9]{2}|[1-9]{1}[0-9]{0,12}(\.[0-9]{2})?)$",
                            }
                        )
                        p_icms: str = field(
                            metadata={
                                "name": "pICMS",
                                "type": "Element",
                                "namespace": "http://www.portalfiscal.inf.br/nfe",
                                "white_space": "preserve",
                                "pattern": r"^(?:0|0\.[0-9]{2,4}|[1-9]{1}[0-9]{0,2}(\.[0-9]{2,4})?)$",
                            }
                        )
                        v_icms: str = field(
                            metadata={
                                "name": "vICMS",
                                "type": "Element",
                                "namespace": "http://www.portalfiscal.inf.br/nfe",
                                "white_space": "preserve",
                                "pattern": r"^(?:0|0\.[0-9]{2}|[1-9]{1}[0-9]{0,12}(\.[0-9]{2})?)$",
                            }
                        )
                        v_bcfcp: str | None = field(
                            default=None,
                            metadata={
                                "name": "vBCFCP",
                                "type": "Element",
                                "namespace": "http://www.portalfiscal.inf.br/nfe",
                                "white_space": "preserve",
                                "pattern": r"^(?:0|0\.[0-9]{2}|[1-9]{1}[0-9]{0,12}(\.[0-9]{2})?)$",
                            },
                        )
                        p_fcp: str | None = field(
                            default=None,
                            metadata={
                                "name": "pFCP",
                                "type": "Element",
                                "namespace": "http://www.portalfiscal.inf.br/nfe",
                                "white_space": "preserve",
                                "pattern": r"^(?:0\.[0-9]{2,4}|[1-9]{1}[0-9]{0,2}(\.[0-9]{2,4})?)$",
                            },
                        )
                        v_fcp: str | None = field(
                            default=None,
                            metadata={
                                "name": "vFCP",
                                "type": "Element",
                                "namespace": "http://www.portalfiscal.inf.br/nfe",
                                "white_space": "preserve",
                                "pattern": r"^(?:0|0\.[0-9]{2}|[1-9]{1}[0-9]{0,12}(\.[0-9]{2})?)$",
                            },
                        )
                        mod_bcst: ICMS70modBCST = field(
                            metadata={
                                "name": "modBCST",
                                "type": "Element",
                                "namespace": "http://www.portalfiscal.inf.br/nfe",
                                "white_space": "preserve",
                            }
                        )
                        p_mvast: str | None = field(
                            default=None,
                            metadata={
                                "name": "pMVAST",
                                "type": "Element",
                                "namespace": "http://www.portalfiscal.inf.br/nfe",
                                "white_space": "preserve",
                                "pattern": r"^(?:0\.[0-9]{2,4}|[1-9]{1}[0-9]{0,2}(\.[0-9]{2,4})?)$",
                            },
                        )
                        p_red_bcst: str | None = field(
                            default=None,
                            metadata={
                                "name": "pRedBCST",
                                "type": "Element",
                                "namespace": "http://www.portalfiscal.inf.br/nfe",
                                "white_space": "preserve",
                                "pattern": r"^(?:0\.[0-9]{2,4}|[1-9]{1}[0-9]{0,2}(\.[0-9]{2,4})?)$",
                            },
                        )
                        v_bcst: str = field(
                            metadata={
                                "name": "vBCST",
                                "type": "Element",
                                "namespace": "http://www.portalfiscal.inf.br/nfe",
                                "white_space": "preserve",
                                "pattern": r"^(?:0|0\.[0-9]{2}|[1-9]{1}[0-9]{0,12}(\.[0-9]{2})?)$",
                            }
                        )
                        p_icmsst: str = field(
                            metadata={
                                "name": "pICMSST",
                                "type": "Element",
                                "namespace": "http://www.portalfiscal.inf.br/nfe",
                                "white_space": "preserve",
                                "pattern": r"^(?:0|0\.[0-9]{2,4}|[1-9]{1}[0-9]{0,2}(\.[0-9]{2,4})?)$",
                            }
                        )
                        v_icmsst: str = field(
                            metadata={
                                "name": "vICMSST",
                                "type": "Element",
                                "namespace": "http://www.portalfiscal.inf.br/nfe",
                                "white_space": "preserve",
                                "pattern": r"^(?:0|0\.[0-9]{2}|[1-9]{1}[0-9]{0,12}(\.[0-9]{2})?)$",
                            }
                        )
                        v_bcfcpst: str | None = field(
                            default=None,
                            metadata={
                                "name": "vBCFCPST",
                                "type": "Element",
                                "namespace": "http://www.portalfiscal.inf.br/nfe",
                                "white_space": "preserve",
                                "pattern": r"^(?:0|0\.[0-9]{2}|[1-9]{1}[0-9]{0,12}(\.[0-9]{2})?)$",
                            },
                        )
                        p_fcpst: str | None = field(
                            default=None,
                            metadata={
                                "name": "pFCPST",
                                "type": "Element",
                                "namespace": "http://www.portalfiscal.inf.br/nfe",
                                "white_space": "preserve",
                                "pattern": r"^(?:0\.[0-9]{2,4}|[1-9]{1}[0-9]{0,2}(\.[0-9]{2,4})?)$",
                            },
                        )
                        v_fcpst: str | None = field(
                            default=None,
                            metadata={
                                "name": "vFCPST",
                                "type": "Element",
                                "namespace": "http://www.portalfiscal.inf.br/nfe",
                                "white_space": "preserve",
                                "pattern": r"^(?:0|0\.[0-9]{2}|[1-9]{1}[0-9]{0,12}(\.[0-9]{2})?)$",
                            },
                        )
                        v_icmsdeson: str | None = field(
                            default=None,
                            metadata={
                                "name": "vICMSDeson",
                                "type": "Element",
                                "namespace": "http://www.portalfiscal.inf.br/nfe",
                                "white_space": "preserve",
                                "pattern": r"^(?:0|0\.[0-9]{2}|[1-9]{1}[0-9]{0,12}(\.[0-9]{2})?)$",
                            },
                        )
                        mot_des_icms: ICMS70motDesICMS | None = field(
                            default=None,
                            metadata={
                                "name": "motDesICMS",
                                "type": "Element",
                                "namespace": "http://www.portalfiscal.inf.br/nfe",
                                "white_space": "preserve",
                            },
                        )
                        ind_deduz_deson: ICMS70indDeduzDeson | None = field(
                            default=None,
                            metadata={
                                "name": "indDeduzDeson",
                                "type": "Element",
                                "namespace": "http://www.portalfiscal.inf.br/nfe",
                                "white_space": "preserve",
                            },
                        )
                        v_icmsstdeson: str | None = field(
                            default=None,
                            metadata={
                                "name": "vICMSSTDeson",
                                "type": "Element",
                                "namespace": "http://www.portalfiscal.inf.br/nfe",
                                "white_space": "preserve",
                                "pattern": r"^(?:0|0\.[0-9]{2}|[1-9]{1}[0-9]{0,12}(\.[0-9]{2})?)$",
                            },
                        )
                        mot_des_icmsst: ICMS70motDesICMSST | None = field(
                            default=None,
                            metadata={
                                "name": "motDesICMSST",
                                "type": "Element",
                                "namespace": "http://www.portalfiscal.inf.br/nfe",
                                "white_space": "preserve",
                            },
                        )

                    @dataclass(kw_only=True)
                    class ICMS90:
                        """
                        :ivar orig: origem da mercadoria: 0 - Nacional 1
                            - Estrangeira - Importação direta 2 -
                            Estrangeira - Adquirida no mercado interno
                        :ivar cst: Tributação pelo ICMS 90 - Outras
                        :ivar mod_bc: Modalidade de determinação da BC
                            do ICMS: 0 - Margem Valor Agregado (%); 1 -
                            Pauta (valor); 2 - Preço Tabelado Máximo
                            (valor); 3 - Valor da Operação.
                        :ivar v_bc: Valor da BC do ICMS
                        :ivar p_red_bc: Percentual de redução da BC
                        :ivar c_benef_rbc: Código de Benefício Fiscal na
                            UF aplicado ao item quando houver RBC.
                        :ivar p_icms: Alíquota do ICMS
                        :ivar v_icmsop: Valor do ICMS da Operação
                        :ivar p_dif: Percentual do diferemento
                        :ivar v_icmsdif: Valor do ICMS da diferido
                        :ivar v_icms: Valor do ICMS
                        :ivar v_bcfcp: Valor da Base de cálculo do FCP.
                        :ivar p_fcp: Percentual de ICMS relativo ao
                            Fundo de Combate à Pobreza (FCP).
                        :ivar v_fcp: Valor do ICMS relativo ao Fundo de
                            Combate à Pobreza (FCP).
                        :ivar p_fcpdif: Percentual do diferimento do
                            ICMS relativo ao Fundo de Combate à Pobreza
                            (FCP).
                        :ivar v_fcpdif: Valor do ICMS relativo ao Fundo
                            de Combate à Pobreza (FCP) diferido.
                        :ivar v_fcpefet: Valor efetivo do ICMS relativo
                            ao Fundo de Combate à Pobreza (FCP).
                        :ivar mod_bcst: Modalidade de determinação da BC
                            do ICMS ST: 0 – Preço tabelado ou máximo
                            sugerido; 1 - Lista Negativa (valor); 2 -
                            Lista Positiva (valor); 3 - Lista Neutra
                            (valor); 4 - Margem Valor Agregado (%); 5 -
                            Pauta (valor); 6 - Valor da Operação.
                        :ivar p_mvast: Percentual da Margem de Valor
                            Adicionado ICMS ST
                        :ivar p_red_bcst: Percentual de redução da BC
                            ICMS ST
                        :ivar v_bcst: Valor da BC do ICMS ST
                        :ivar p_icmsst: Alíquota do ICMS ST
                        :ivar v_icmsst: Valor do ICMS ST
                        :ivar v_bcfcpst: Valor da Base de cálculo do
                            FCP.
                        :ivar p_fcpst: Percentual de FCP retido por
                            substituição tributária.
                        :ivar v_fcpst: Valor do FCP retido por
                            substituição tributária.
                        :ivar v_icmsdeson: Valor do ICMS de desoneração
                        :ivar mot_des_icms: Motivo da desoneração do
                            ICMS:3-Uso na
                            agropecuária;9-Outros;12-Fomento
                            agropecuário
                        :ivar ind_deduz_deson: Indica se o valor do ICMS
                            desonerado (vICMSDeson) deduz do valor do
                            item (vProd): 0=Valor do ICMS desonerado
                            (vICMSDeson) não deduz do valor do item
                            (vProd) / total da NF-e; 1=Valor do ICMS
                            desonerado (vICMSDeson) deduz do valor do
                            item (vProd) / total da NF-e.
                        :ivar v_icmsstdeson: Valor do ICMS-ST
                            desonerado.
                        :ivar mot_des_icmsst: Motivo da desoneração do
                            ICMS-ST: 3-Uso na agropecuária; 9-Outros;
                            12-Fomento agropecuário.
                        """

                        orig: Torig = field(
                            metadata={
                                "type": "Element",
                                "namespace": "http://www.portalfiscal.inf.br/nfe",
                            }
                        )
                        cst: ICMS90CST = field(
                            metadata={
                                "name": "CST",
                                "type": "Element",
                                "namespace": "http://www.portalfiscal.inf.br/nfe",
                                "white_space": "preserve",
                            }
                        )
                        mod_bc: ICMS90modBC | None = field(
                            default=None,
                            metadata={
                                "name": "modBC",
                                "type": "Element",
                                "namespace": "http://www.portalfiscal.inf.br/nfe",
                                "white_space": "preserve",
                            },
                        )
                        v_bc: str | None = field(
                            default=None,
                            metadata={
                                "name": "vBC",
                                "type": "Element",
                                "namespace": "http://www.portalfiscal.inf.br/nfe",
                                "white_space": "preserve",
                                "pattern": r"^(?:0|0\.[0-9]{2}|[1-9]{1}[0-9]{0,12}(\.[0-9]{2})?)$",
                            },
                        )
                        p_red_bc: str | None = field(
                            default=None,
                            metadata={
                                "name": "pRedBC",
                                "type": "Element",
                                "namespace": "http://www.portalfiscal.inf.br/nfe",
                                "white_space": "preserve",
                                "pattern": r"^(?:0\.[0-9]{2,4}|[1-9]{1}[0-9]{0,2}(\.[0-9]{2,4})?)$",
                            },
                        )
                        c_benef_rbc: str | None = field(
                            default=None,
                            metadata={
                                "name": "cBenefRBC",
                                "type": "Element",
                                "namespace": "http://www.portalfiscal.inf.br/nfe",
                                "white_space": "preserve",
                                "pattern": r"^(?:[!-ÿ]{8}|[!-ÿ]{10})$",
                            },
                        )
                        p_icms: str | None = field(
                            default=None,
                            metadata={
                                "name": "pICMS",
                                "type": "Element",
                                "namespace": "http://www.portalfiscal.inf.br/nfe",
                                "white_space": "preserve",
                                "pattern": r"^(?:0|0\.[0-9]{2,4}|[1-9]{1}[0-9]{0,2}(\.[0-9]{2,4})?)$",
                            },
                        )
                        v_icmsop: str | None = field(
                            default=None,
                            metadata={
                                "name": "vICMSOp",
                                "type": "Element",
                                "namespace": "http://www.portalfiscal.inf.br/nfe",
                                "white_space": "preserve",
                                "pattern": r"^(?:0|0\.[0-9]{2}|[1-9]{1}[0-9]{0,12}(\.[0-9]{2})?)$",
                            },
                        )
                        p_dif: str | None = field(
                            default=None,
                            metadata={
                                "name": "pDif",
                                "type": "Element",
                                "namespace": "http://www.portalfiscal.inf.br/nfe",
                                "white_space": "preserve",
                                "pattern": r"^(?:0(\.[0-9]{2,4})?|[1-9]{1}[0-9]{0,1}(\.[0-9]{2,4})?|100(\.0{2,4})?)$",
                            },
                        )
                        v_icmsdif: str | None = field(
                            default=None,
                            metadata={
                                "name": "vICMSDif",
                                "type": "Element",
                                "namespace": "http://www.portalfiscal.inf.br/nfe",
                                "white_space": "preserve",
                                "pattern": r"^(?:0|0\.[0-9]{2}|[1-9]{1}[0-9]{0,12}(\.[0-9]{2})?)$",
                            },
                        )
                        v_icms: str | None = field(
                            default=None,
                            metadata={
                                "name": "vICMS",
                                "type": "Element",
                                "namespace": "http://www.portalfiscal.inf.br/nfe",
                                "white_space": "preserve",
                                "pattern": r"^(?:0|0\.[0-9]{2}|[1-9]{1}[0-9]{0,12}(\.[0-9]{2})?)$",
                            },
                        )
                        v_bcfcp: str | None = field(
                            default=None,
                            metadata={
                                "name": "vBCFCP",
                                "type": "Element",
                                "namespace": "http://www.portalfiscal.inf.br/nfe",
                                "white_space": "preserve",
                                "pattern": r"^(?:0|0\.[0-9]{2}|[1-9]{1}[0-9]{0,12}(\.[0-9]{2})?)$",
                            },
                        )
                        p_fcp: str | None = field(
                            default=None,
                            metadata={
                                "name": "pFCP",
                                "type": "Element",
                                "namespace": "http://www.portalfiscal.inf.br/nfe",
                                "white_space": "preserve",
                                "pattern": r"^(?:0\.[0-9]{2,4}|[1-9]{1}[0-9]{0,2}(\.[0-9]{2,4})?)$",
                            },
                        )
                        v_fcp: str | None = field(
                            default=None,
                            metadata={
                                "name": "vFCP",
                                "type": "Element",
                                "namespace": "http://www.portalfiscal.inf.br/nfe",
                                "white_space": "preserve",
                                "pattern": r"^(?:0|0\.[0-9]{2}|[1-9]{1}[0-9]{0,12}(\.[0-9]{2})?)$",
                            },
                        )
                        p_fcpdif: str | None = field(
                            default=None,
                            metadata={
                                "name": "pFCPDif",
                                "type": "Element",
                                "namespace": "http://www.portalfiscal.inf.br/nfe",
                                "white_space": "preserve",
                                "pattern": r"^(?:0\.[0-9]{2,4}|[1-9]{1}[0-9]{0,2}(\.[0-9]{2,4})?)$",
                            },
                        )
                        v_fcpdif: str | None = field(
                            default=None,
                            metadata={
                                "name": "vFCPDif",
                                "type": "Element",
                                "namespace": "http://www.portalfiscal.inf.br/nfe",
                                "white_space": "preserve",
                                "pattern": r"^(?:0|0\.[0-9]{2}|[1-9]{1}[0-9]{0,12}(\.[0-9]{2})?)$",
                            },
                        )
                        v_fcpefet: str | None = field(
                            default=None,
                            metadata={
                                "name": "vFCPEfet",
                                "type": "Element",
                                "namespace": "http://www.portalfiscal.inf.br/nfe",
                                "white_space": "preserve",
                                "pattern": r"^(?:0|0\.[0-9]{2}|[1-9]{1}[0-9]{0,12}(\.[0-9]{2})?)$",
                            },
                        )
                        mod_bcst: ICMS90modBCST | None = field(
                            default=None,
                            metadata={
                                "name": "modBCST",
                                "type": "Element",
                                "namespace": "http://www.portalfiscal.inf.br/nfe",
                                "white_space": "preserve",
                            },
                        )
                        p_mvast: str | None = field(
                            default=None,
                            metadata={
                                "name": "pMVAST",
                                "type": "Element",
                                "namespace": "http://www.portalfiscal.inf.br/nfe",
                                "white_space": "preserve",
                                "pattern": r"^(?:0\.[0-9]{2,4}|[1-9]{1}[0-9]{0,2}(\.[0-9]{2,4})?)$",
                            },
                        )
                        p_red_bcst: str | None = field(
                            default=None,
                            metadata={
                                "name": "pRedBCST",
                                "type": "Element",
                                "namespace": "http://www.portalfiscal.inf.br/nfe",
                                "white_space": "preserve",
                                "pattern": r"^(?:0\.[0-9]{2,4}|[1-9]{1}[0-9]{0,2}(\.[0-9]{2,4})?)$",
                            },
                        )
                        v_bcst: str | None = field(
                            default=None,
                            metadata={
                                "name": "vBCST",
                                "type": "Element",
                                "namespace": "http://www.portalfiscal.inf.br/nfe",
                                "white_space": "preserve",
                                "pattern": r"^(?:0|0\.[0-9]{2}|[1-9]{1}[0-9]{0,12}(\.[0-9]{2})?)$",
                            },
                        )
                        p_icmsst: str | None = field(
                            default=None,
                            metadata={
                                "name": "pICMSST",
                                "type": "Element",
                                "namespace": "http://www.portalfiscal.inf.br/nfe",
                                "white_space": "preserve",
                                "pattern": r"^(?:0|0\.[0-9]{2,4}|[1-9]{1}[0-9]{0,2}(\.[0-9]{2,4})?)$",
                            },
                        )
                        v_icmsst: str | None = field(
                            default=None,
                            metadata={
                                "name": "vICMSST",
                                "type": "Element",
                                "namespace": "http://www.portalfiscal.inf.br/nfe",
                                "white_space": "preserve",
                                "pattern": r"^(?:0|0\.[0-9]{2}|[1-9]{1}[0-9]{0,12}(\.[0-9]{2})?)$",
                            },
                        )
                        v_bcfcpst: str | None = field(
                            default=None,
                            metadata={
                                "name": "vBCFCPST",
                                "type": "Element",
                                "namespace": "http://www.portalfiscal.inf.br/nfe",
                                "white_space": "preserve",
                                "pattern": r"^(?:0|0\.[0-9]{2}|[1-9]{1}[0-9]{0,12}(\.[0-9]{2})?)$",
                            },
                        )
                        p_fcpst: str | None = field(
                            default=None,
                            metadata={
                                "name": "pFCPST",
                                "type": "Element",
                                "namespace": "http://www.portalfiscal.inf.br/nfe",
                                "white_space": "preserve",
                                "pattern": r"^(?:0\.[0-9]{2,4}|[1-9]{1}[0-9]{0,2}(\.[0-9]{2,4})?)$",
                            },
                        )
                        v_fcpst: str | None = field(
                            default=None,
                            metadata={
                                "name": "vFCPST",
                                "type": "Element",
                                "namespace": "http://www.portalfiscal.inf.br/nfe",
                                "white_space": "preserve",
                                "pattern": r"^(?:0|0\.[0-9]{2}|[1-9]{1}[0-9]{0,12}(\.[0-9]{2})?)$",
                            },
                        )
                        v_icmsdeson: str | None = field(
                            default=None,
                            metadata={
                                "name": "vICMSDeson",
                                "type": "Element",
                                "namespace": "http://www.portalfiscal.inf.br/nfe",
                                "white_space": "preserve",
                                "pattern": r"^(?:0|0\.[0-9]{2}|[1-9]{1}[0-9]{0,12}(\.[0-9]{2})?)$",
                            },
                        )
                        mot_des_icms: ICMS90motDesICMS | None = field(
                            default=None,
                            metadata={
                                "name": "motDesICMS",
                                "type": "Element",
                                "namespace": "http://www.portalfiscal.inf.br/nfe",
                                "white_space": "preserve",
                            },
                        )
                        ind_deduz_deson: ICMS90indDeduzDeson | None = field(
                            default=None,
                            metadata={
                                "name": "indDeduzDeson",
                                "type": "Element",
                                "namespace": "http://www.portalfiscal.inf.br/nfe",
                                "white_space": "preserve",
                            },
                        )
                        v_icmsstdeson: str | None = field(
                            default=None,
                            metadata={
                                "name": "vICMSSTDeson",
                                "type": "Element",
                                "namespace": "http://www.portalfiscal.inf.br/nfe",
                                "white_space": "preserve",
                                "pattern": r"^(?:0|0\.[0-9]{2}|[1-9]{1}[0-9]{0,12}(\.[0-9]{2})?)$",
                            },
                        )
                        mot_des_icmsst: ICMS90motDesICMSST | None = field(
                            default=None,
                            metadata={
                                "name": "motDesICMSST",
                                "type": "Element",
                                "namespace": "http://www.portalfiscal.inf.br/nfe",
                                "white_space": "preserve",
                            },
                        )

                    @dataclass(kw_only=True)
                    class ICMSPart:
                        """
                        :ivar orig: origem da mercadoria: 0 - Nacional 1
                            - Estrangeira - Importação direta 2 -
                            Estrangeira - Adquirida no mercado interno
                        :ivar cst: Tributação pelo ICMS 10 - Tributada e
                            com cobrança do ICMS por substituição
                            tributária; 20 – Redução de base de cálculo
                            90 – Outros.
                        :ivar mod_bc: Modalidade de determinação da BC
                            do ICMS: 0 - Margem Valor Agregado (%); 1 -
                            Pauta (valor); 2 - Preço Tabelado Máximo
                            (valor); 3 - Valor da Operação.
                        :ivar v_bc: Valor da BC do ICMS
                        :ivar p_red_bc: Percentual de redução da BC
                        :ivar p_icms: Alíquota do ICMS
                        :ivar v_icms: Valor do ICMS
                        :ivar mod_bcst: Modalidade de determinação da BC
                            do ICMS ST: 0 – Preço tabelado ou máximo
                            sugerido; 1 - Lista Negativa (valor); 2 -
                            Lista Positiva (valor); 3 - Lista Neutra
                            (valor); 4 - Margem Valor Agregado (%); 5 -
                            Pauta (valor). 6 - Valor da Operação
                        :ivar p_mvast: Percentual da Margem de Valor
                            Adicionado ICMS ST
                        :ivar p_red_bcst: Percentual de redução da BC
                            ICMS ST
                        :ivar v_bcst: Valor da BC do ICMS ST
                        :ivar p_icmsst: Alíquota do ICMS ST
                        :ivar v_icmsst: Valor do ICMS ST
                        :ivar v_bcfcpst: Valor da Base de cálculo do FCP
                            retido por substituicao tributaria.
                        :ivar p_fcpst: Percentual de FCP retido por
                            substituição tributária.
                        :ivar v_fcpst: Valor do FCP retido por
                            substituição tributária.
                        :ivar p_bcop: Percentual para determinação do
                            valor  da Base de Cálculo da operação
                            própria.
                        :ivar ufst: Sigla da UF para qual é devido o
                            ICMS ST da operação.
                        :ivar v_icmsdeson: Valor do ICMS de desoneração
                        :ivar mot_des_icms: Motivo da desoneração do
                            ICMS:9-Outros;10=Deficiente Condutor
                            (Convênio ICMS 38/12) 11=Deficiente Não
                            Condutor (Convênio ICMS 38/12)
                        :ivar ind_deduz_deson: Indica se o valor do ICMS
                            desonerado (vICMSDeson) deduz do valor do
                            item (vProd): 0=Valor do ICMS desonerado
                            (vICMSDeson) não deduz do valor do item
                            (vProd) / total da NF-e; 1=Valor do ICMS
                            desonerado (vICMSDeson) deduz do valor do
                            item (vProd) / total da NF-e.
                        """

                        orig: Torig = field(
                            metadata={
                                "type": "Element",
                                "namespace": "http://www.portalfiscal.inf.br/nfe",
                            }
                        )
                        cst: ICMSPartCST = field(
                            metadata={
                                "name": "CST",
                                "type": "Element",
                                "namespace": "http://www.portalfiscal.inf.br/nfe",
                                "white_space": "preserve",
                            }
                        )
                        mod_bc: ICMSPartmodBC = field(
                            metadata={
                                "name": "modBC",
                                "type": "Element",
                                "namespace": "http://www.portalfiscal.inf.br/nfe",
                                "white_space": "preserve",
                            }
                        )
                        v_bc: str = field(
                            metadata={
                                "name": "vBC",
                                "type": "Element",
                                "namespace": "http://www.portalfiscal.inf.br/nfe",
                                "white_space": "preserve",
                                "pattern": r"^(?:0|0\.[0-9]{2}|[1-9]{1}[0-9]{0,12}(\.[0-9]{2})?)$",
                            }
                        )
                        p_red_bc: str | None = field(
                            default=None,
                            metadata={
                                "name": "pRedBC",
                                "type": "Element",
                                "namespace": "http://www.portalfiscal.inf.br/nfe",
                                "white_space": "preserve",
                                "pattern": r"^(?:0\.[0-9]{2,4}|[1-9]{1}[0-9]{0,2}(\.[0-9]{2,4})?)$",
                            },
                        )
                        p_icms: str = field(
                            metadata={
                                "name": "pICMS",
                                "type": "Element",
                                "namespace": "http://www.portalfiscal.inf.br/nfe",
                                "white_space": "preserve",
                                "pattern": r"^(?:0|0\.[0-9]{2,4}|[1-9]{1}[0-9]{0,2}(\.[0-9]{2,4})?)$",
                            }
                        )
                        v_icms: str = field(
                            metadata={
                                "name": "vICMS",
                                "type": "Element",
                                "namespace": "http://www.portalfiscal.inf.br/nfe",
                                "white_space": "preserve",
                                "pattern": r"^(?:0|0\.[0-9]{2}|[1-9]{1}[0-9]{0,12}(\.[0-9]{2})?)$",
                            }
                        )
                        mod_bcst: ICMSPartmodBCST = field(
                            metadata={
                                "name": "modBCST",
                                "type": "Element",
                                "namespace": "http://www.portalfiscal.inf.br/nfe",
                                "white_space": "preserve",
                            }
                        )
                        p_mvast: str | None = field(
                            default=None,
                            metadata={
                                "name": "pMVAST",
                                "type": "Element",
                                "namespace": "http://www.portalfiscal.inf.br/nfe",
                                "white_space": "preserve",
                                "pattern": r"^(?:0\.[0-9]{2,4}|[1-9]{1}[0-9]{0,2}(\.[0-9]{2,4})?)$",
                            },
                        )
                        p_red_bcst: str | None = field(
                            default=None,
                            metadata={
                                "name": "pRedBCST",
                                "type": "Element",
                                "namespace": "http://www.portalfiscal.inf.br/nfe",
                                "white_space": "preserve",
                                "pattern": r"^(?:0\.[0-9]{2,4}|[1-9]{1}[0-9]{0,2}(\.[0-9]{2,4})?)$",
                            },
                        )
                        v_bcst: str = field(
                            metadata={
                                "name": "vBCST",
                                "type": "Element",
                                "namespace": "http://www.portalfiscal.inf.br/nfe",
                                "white_space": "preserve",
                                "pattern": r"^(?:0|0\.[0-9]{2}|[1-9]{1}[0-9]{0,12}(\.[0-9]{2})?)$",
                            }
                        )
                        p_icmsst: str = field(
                            metadata={
                                "name": "pICMSST",
                                "type": "Element",
                                "namespace": "http://www.portalfiscal.inf.br/nfe",
                                "white_space": "preserve",
                                "pattern": r"^(?:0|0\.[0-9]{2,4}|[1-9]{1}[0-9]{0,2}(\.[0-9]{2,4})?)$",
                            }
                        )
                        v_icmsst: str = field(
                            metadata={
                                "name": "vICMSST",
                                "type": "Element",
                                "namespace": "http://www.portalfiscal.inf.br/nfe",
                                "white_space": "preserve",
                                "pattern": r"^(?:0|0\.[0-9]{2}|[1-9]{1}[0-9]{0,12}(\.[0-9]{2})?)$",
                            }
                        )
                        v_bcfcpst: str | None = field(
                            default=None,
                            metadata={
                                "name": "vBCFCPST",
                                "type": "Element",
                                "namespace": "http://www.portalfiscal.inf.br/nfe",
                                "white_space": "preserve",
                                "pattern": r"^(?:0|0\.[0-9]{2}|[1-9]{1}[0-9]{0,12}(\.[0-9]{2})?)$",
                            },
                        )
                        p_fcpst: str | None = field(
                            default=None,
                            metadata={
                                "name": "pFCPST",
                                "type": "Element",
                                "namespace": "http://www.portalfiscal.inf.br/nfe",
                                "white_space": "preserve",
                                "pattern": r"^(?:0\.[0-9]{2,4}|[1-9]{1}[0-9]{0,2}(\.[0-9]{2,4})?)$",
                            },
                        )
                        v_fcpst: str | None = field(
                            default=None,
                            metadata={
                                "name": "vFCPST",
                                "type": "Element",
                                "namespace": "http://www.portalfiscal.inf.br/nfe",
                                "white_space": "preserve",
                                "pattern": r"^(?:0|0\.[0-9]{2}|[1-9]{1}[0-9]{0,12}(\.[0-9]{2})?)$",
                            },
                        )
                        p_bcop: str = field(
                            metadata={
                                "name": "pBCOp",
                                "type": "Element",
                                "namespace": "http://www.portalfiscal.inf.br/nfe",
                                "white_space": "preserve",
                                "pattern": r"^(?:0\.[0-9]{2,4}|[1-9]{1}[0-9]{0,2}(\.[0-9]{2,4})?)$",
                            }
                        )
                        ufst: TUf = field(
                            metadata={
                                "name": "UFST",
                                "type": "Element",
                                "namespace": "http://www.portalfiscal.inf.br/nfe",
                            }
                        )
                        v_icmsdeson: str | None = field(
                            default=None,
                            metadata={
                                "name": "vICMSDeson",
                                "type": "Element",
                                "namespace": "http://www.portalfiscal.inf.br/nfe",
                                "white_space": "preserve",
                                "pattern": r"^(?:0|0\.[0-9]{2}|[1-9]{1}[0-9]{0,12}(\.[0-9]{2})?)$",
                            },
                        )
                        mot_des_icms: ICMSPartmotDesICMS | None = field(
                            default=None,
                            metadata={
                                "name": "motDesICMS",
                                "type": "Element",
                                "namespace": "http://www.portalfiscal.inf.br/nfe",
                                "white_space": "preserve",
                            },
                        )
                        ind_deduz_deson: ICMSPartindDeduzDeson | None = field(
                            default=None,
                            metadata={
                                "name": "indDeduzDeson",
                                "type": "Element",
                                "namespace": "http://www.portalfiscal.inf.br/nfe",
                                "white_space": "preserve",
                            },
                        )

                    @dataclass(kw_only=True)
                    class ICMSST:
                        """
                        :ivar orig: origem da mercadoria: 0 - Nacional 1
                            - Estrangeira - Importação direta 2 -
                            Estrangeira - Adquirida no mercado interno
                        :ivar cst: Tributação pelo ICMS 41-Não
                            Tributado. 60-Cobrado anteriormente por
                            substituição tributária.
                        :ivar v_bcstret: Informar o valor da BC do ICMS
                            ST retido na UF remetente
                        :ivar p_st: Aliquota suportada pelo consumidor
                            final.
                        :ivar v_icmssubstituto: Valor do ICMS Próprio do
                            Substituto cobrado em operação anterior
                        :ivar v_icmsstret: Informar o valor do ICMS ST
                            retido na UF remetente (iv2.0))
                        :ivar v_bcfcpstret: Informar o valor da Base de
                            Cálculo do FCP retido anteriormente por ST.
                        :ivar p_fcpstret: Percentual relativo ao Fundo
                            de Combate à Pobreza (FCP) retido por
                            substituição tributária.
                        :ivar v_fcpstret: Valor do ICMS relativo ao
                            Fundo de Combate à Pobreza (FCP) retido por
                            substituição tributária.
                        :ivar v_bcstdest: Informar o valor da BC do ICMS
                            ST da UF destino
                        :ivar v_icmsstdest: Informar o valor da BC do
                            ICMS ST da UF destino (v2.0)
                        :ivar p_red_bcefet: Percentual de redução da
                            base de cálculo efetiva.
                        :ivar v_bcefet: Valor da base de cálculo
                            efetiva.
                        :ivar p_icmsefet: Alíquota do ICMS efetivo.
                        :ivar v_icmsefet: Valor do ICMS efetivo.
                        """

                        orig: Torig = field(
                            metadata={
                                "type": "Element",
                                "namespace": "http://www.portalfiscal.inf.br/nfe",
                            }
                        )
                        cst: ICMSSTCST = field(
                            metadata={
                                "name": "CST",
                                "type": "Element",
                                "namespace": "http://www.portalfiscal.inf.br/nfe",
                                "white_space": "preserve",
                            }
                        )
                        v_bcstret: str = field(
                            metadata={
                                "name": "vBCSTRet",
                                "type": "Element",
                                "namespace": "http://www.portalfiscal.inf.br/nfe",
                                "white_space": "preserve",
                                "pattern": r"^(?:0|0\.[0-9]{2}|[1-9]{1}[0-9]{0,12}(\.[0-9]{2})?)$",
                            }
                        )
                        p_st: str | None = field(
                            default=None,
                            metadata={
                                "name": "pST",
                                "type": "Element",
                                "namespace": "http://www.portalfiscal.inf.br/nfe",
                                "white_space": "preserve",
                                "pattern": r"^(?:0\.[0-9]{2,4}|[1-9]{1}[0-9]{0,2}(\.[0-9]{2,4})?)$",
                            },
                        )
                        v_icmssubstituto: str | None = field(
                            default=None,
                            metadata={
                                "name": "vICMSSubstituto",
                                "type": "Element",
                                "namespace": "http://www.portalfiscal.inf.br/nfe",
                                "white_space": "preserve",
                                "pattern": r"^(?:0|0\.[0-9]{2}|[1-9]{1}[0-9]{0,12}(\.[0-9]{2})?)$",
                            },
                        )
                        v_icmsstret: str = field(
                            metadata={
                                "name": "vICMSSTRet",
                                "type": "Element",
                                "namespace": "http://www.portalfiscal.inf.br/nfe",
                                "white_space": "preserve",
                                "pattern": r"^(?:0|0\.[0-9]{2}|[1-9]{1}[0-9]{0,12}(\.[0-9]{2})?)$",
                            }
                        )
                        v_bcfcpstret: str | None = field(
                            default=None,
                            metadata={
                                "name": "vBCFCPSTRet",
                                "type": "Element",
                                "namespace": "http://www.portalfiscal.inf.br/nfe",
                                "white_space": "preserve",
                                "pattern": r"^(?:0|0\.[0-9]{2}|[1-9]{1}[0-9]{0,12}(\.[0-9]{2})?)$",
                            },
                        )
                        p_fcpstret: str | None = field(
                            default=None,
                            metadata={
                                "name": "pFCPSTRet",
                                "type": "Element",
                                "namespace": "http://www.portalfiscal.inf.br/nfe",
                                "white_space": "preserve",
                                "pattern": r"^(?:0\.[0-9]{2,4}|[1-9]{1}[0-9]{0,2}(\.[0-9]{2,4})?)$",
                            },
                        )
                        v_fcpstret: str | None = field(
                            default=None,
                            metadata={
                                "name": "vFCPSTRet",
                                "type": "Element",
                                "namespace": "http://www.portalfiscal.inf.br/nfe",
                                "white_space": "preserve",
                                "pattern": r"^(?:0|0\.[0-9]{2}|[1-9]{1}[0-9]{0,12}(\.[0-9]{2})?)$",
                            },
                        )
                        v_bcstdest: str = field(
                            metadata={
                                "name": "vBCSTDest",
                                "type": "Element",
                                "namespace": "http://www.portalfiscal.inf.br/nfe",
                                "white_space": "preserve",
                                "pattern": r"^(?:0|0\.[0-9]{2}|[1-9]{1}[0-9]{0,12}(\.[0-9]{2})?)$",
                            }
                        )
                        v_icmsstdest: str = field(
                            metadata={
                                "name": "vICMSSTDest",
                                "type": "Element",
                                "namespace": "http://www.portalfiscal.inf.br/nfe",
                                "white_space": "preserve",
                                "pattern": r"^(?:0|0\.[0-9]{2}|[1-9]{1}[0-9]{0,12}(\.[0-9]{2})?)$",
                            }
                        )
                        p_red_bcefet: str | None = field(
                            default=None,
                            metadata={
                                "name": "pRedBCEfet",
                                "type": "Element",
                                "namespace": "http://www.portalfiscal.inf.br/nfe",
                                "white_space": "preserve",
                                "pattern": r"^(?:0\.[0-9]{2,4}|[1-9]{1}[0-9]{0,2}(\.[0-9]{2,4})?)$",
                            },
                        )
                        v_bcefet: str | None = field(
                            default=None,
                            metadata={
                                "name": "vBCEfet",
                                "type": "Element",
                                "namespace": "http://www.portalfiscal.inf.br/nfe",
                                "white_space": "preserve",
                                "pattern": r"^(?:0|0\.[0-9]{2}|[1-9]{1}[0-9]{0,12}(\.[0-9]{2})?)$",
                            },
                        )
                        p_icmsefet: str | None = field(
                            default=None,
                            metadata={
                                "name": "pICMSEfet",
                                "type": "Element",
                                "namespace": "http://www.portalfiscal.inf.br/nfe",
                                "white_space": "preserve",
                                "pattern": r"^(?:0\.[0-9]{2,4}|[1-9]{1}[0-9]{0,2}(\.[0-9]{2,4})?)$",
                            },
                        )
                        v_icmsefet: str | None = field(
                            default=None,
                            metadata={
                                "name": "vICMSEfet",
                                "type": "Element",
                                "namespace": "http://www.portalfiscal.inf.br/nfe",
                                "white_space": "preserve",
                                "pattern": r"^(?:0|0\.[0-9]{2}|[1-9]{1}[0-9]{0,12}(\.[0-9]{2})?)$",
                            },
                        )

                    @dataclass(kw_only=True)
                    class ICMSSN101:
                        """
                        :ivar orig: origem da mercadoria: 0 - Nacional 1
                            - Estrangeira - Importação direta 2 -
                            Estrangeira - Adquirida no mercado interno
                            (v2.0)
                        :ivar csosn: 101- Tributada pelo Simples
                            Nacional com permissão de crédito. (v.2.0)
                        :ivar p_cred_sn: Alíquota aplicável de cálculo
                            do crédito (Simples Nacional). (v2.0)
                        :ivar v_cred_icmssn: Valor crédito do ICMS que
                            pode ser aproveitado nos termos do art. 23
                            da LC 123 (Simples Nacional) (v2.0)
                        """

                        orig: Torig = field(
                            metadata={
                                "type": "Element",
                                "namespace": "http://www.portalfiscal.inf.br/nfe",
                            }
                        )
                        csosn: ICMSSN101CSOSN = field(
                            metadata={
                                "name": "CSOSN",
                                "type": "Element",
                                "namespace": "http://www.portalfiscal.inf.br/nfe",
                                "white_space": "preserve",
                            }
                        )
                        p_cred_sn: str = field(
                            metadata={
                                "name": "pCredSN",
                                "type": "Element",
                                "namespace": "http://www.portalfiscal.inf.br/nfe",
                                "white_space": "preserve",
                                "pattern": r"^(?:0|0\.[0-9]{2,4}|[1-9]{1}[0-9]{0,2}(\.[0-9]{2,4})?)$",
                            }
                        )
                        v_cred_icmssn: str = field(
                            metadata={
                                "name": "vCredICMSSN",
                                "type": "Element",
                                "namespace": "http://www.portalfiscal.inf.br/nfe",
                                "white_space": "preserve",
                                "pattern": r"^(?:0|0\.[0-9]{2}|[1-9]{1}[0-9]{0,12}(\.[0-9]{2})?)$",
                            }
                        )

                    @dataclass(kw_only=True)
                    class ICMSSN102:
                        """
                        :ivar orig: origem da mercadoria: 0 - Nacional 1
                            - Estrangeira - Importação direta 2 -
                            Estrangeira - Adquirida no mercado interno
                            (v2.0)
                        :ivar csosn: 102- Tributada pelo Simples
                            Nacional sem permissão de crédito. 103 –
                            Isenção do ICMS  no Simples Nacional para
                            faixa de receita bruta. 300 – Imune. 400 –
                            Não tributda pelo Simples Nacional (v.2.0)
                            (v.2.0)
                        """

                        orig: Torig | None = field(
                            default=None,
                            metadata={
                                "type": "Element",
                                "namespace": "http://www.portalfiscal.inf.br/nfe",
                            },
                        )
                        csosn: ICMSSN102CSOSN = field(
                            metadata={
                                "name": "CSOSN",
                                "type": "Element",
                                "namespace": "http://www.portalfiscal.inf.br/nfe",
                                "white_space": "preserve",
                            }
                        )

                    @dataclass(kw_only=True)
                    class ICMSSN201:
                        """
                        :ivar orig: Origem da mercadoria: 0 – Nacional;
                            1 – Estrangeira – Importação direta; 2 –
                            Estrangeira – Adquirida no mercado interno.
                            (v2.0)
                        :ivar csosn: 201- Tributada pelo Simples
                            Nacional com permissão de crédito e com
                            cobrança do ICMS por Substituição Tributária
                            (v.2.0)
                        :ivar mod_bcst: Modalidade de determinação da BC
                            do ICMS ST: 0 – Preço tabelado ou máximo
                            sugerido; 1 - Lista Negativa (valor); 2 -
                            Lista Positiva (valor); 3 - Lista Neutra
                            (valor); 4 - Margem Valor Agregado (%); 5 -
                            Pauta (valor). (v2.0) 6 - Valor da Operação
                        :ivar p_mvast: Percentual da Margem de Valor
                            Adicionado ICMS ST (v2.0)
                        :ivar p_red_bcst: Percentual de redução da BC
                            ICMS ST  (v2.0)
                        :ivar v_bcst: Valor da BC do ICMS ST (v2.0)
                        :ivar p_icmsst: Alíquota do ICMS ST (v2.0)
                        :ivar v_icmsst: Valor do ICMS ST (v2.0)
                        :ivar v_bcfcpst: Valor da Base de cálculo do
                            FCP.
                        :ivar p_fcpst: Percentual de FCP retido por
                            substituição tributária.
                        :ivar v_fcpst: Valor do FCP retido por
                            substituição tributária.
                        :ivar p_cred_sn: Alíquota aplicável de cálculo
                            do crédito (Simples Nacional). (v2.0)
                        :ivar v_cred_icmssn: Valor crédito do ICMS que
                            pode ser aproveitado nos termos do art. 23
                            da LC 123 (Simples Nacional) (v2.0)
                        """

                        orig: Torig = field(
                            metadata={
                                "type": "Element",
                                "namespace": "http://www.portalfiscal.inf.br/nfe",
                            }
                        )
                        csosn: ICMSSN201CSOSN = field(
                            metadata={
                                "name": "CSOSN",
                                "type": "Element",
                                "namespace": "http://www.portalfiscal.inf.br/nfe",
                                "white_space": "preserve",
                            }
                        )
                        mod_bcst: ICMSSN201modBCST = field(
                            metadata={
                                "name": "modBCST",
                                "type": "Element",
                                "namespace": "http://www.portalfiscal.inf.br/nfe",
                                "white_space": "preserve",
                            }
                        )
                        p_mvast: str | None = field(
                            default=None,
                            metadata={
                                "name": "pMVAST",
                                "type": "Element",
                                "namespace": "http://www.portalfiscal.inf.br/nfe",
                                "white_space": "preserve",
                                "pattern": r"^(?:0\.[0-9]{2,4}|[1-9]{1}[0-9]{0,2}(\.[0-9]{2,4})?)$",
                            },
                        )
                        p_red_bcst: str | None = field(
                            default=None,
                            metadata={
                                "name": "pRedBCST",
                                "type": "Element",
                                "namespace": "http://www.portalfiscal.inf.br/nfe",
                                "white_space": "preserve",
                                "pattern": r"^(?:0\.[0-9]{2,4}|[1-9]{1}[0-9]{0,2}(\.[0-9]{2,4})?)$",
                            },
                        )
                        v_bcst: str = field(
                            metadata={
                                "name": "vBCST",
                                "type": "Element",
                                "namespace": "http://www.portalfiscal.inf.br/nfe",
                                "white_space": "preserve",
                                "pattern": r"^(?:0|0\.[0-9]{2}|[1-9]{1}[0-9]{0,12}(\.[0-9]{2})?)$",
                            }
                        )
                        p_icmsst: str = field(
                            metadata={
                                "name": "pICMSST",
                                "type": "Element",
                                "namespace": "http://www.portalfiscal.inf.br/nfe",
                                "white_space": "preserve",
                                "pattern": r"^(?:0|0\.[0-9]{2,4}|[1-9]{1}[0-9]{0,2}(\.[0-9]{2,4})?)$",
                            }
                        )
                        v_icmsst: str = field(
                            metadata={
                                "name": "vICMSST",
                                "type": "Element",
                                "namespace": "http://www.portalfiscal.inf.br/nfe",
                                "white_space": "preserve",
                                "pattern": r"^(?:0|0\.[0-9]{2}|[1-9]{1}[0-9]{0,12}(\.[0-9]{2})?)$",
                            }
                        )
                        v_bcfcpst: str | None = field(
                            default=None,
                            metadata={
                                "name": "vBCFCPST",
                                "type": "Element",
                                "namespace": "http://www.portalfiscal.inf.br/nfe",
                                "white_space": "preserve",
                                "pattern": r"^(?:0|0\.[0-9]{2}|[1-9]{1}[0-9]{0,12}(\.[0-9]{2})?)$",
                            },
                        )
                        p_fcpst: str | None = field(
                            default=None,
                            metadata={
                                "name": "pFCPST",
                                "type": "Element",
                                "namespace": "http://www.portalfiscal.inf.br/nfe",
                                "white_space": "preserve",
                                "pattern": r"^(?:0\.[0-9]{2,4}|[1-9]{1}[0-9]{0,2}(\.[0-9]{2,4})?)$",
                            },
                        )
                        v_fcpst: str | None = field(
                            default=None,
                            metadata={
                                "name": "vFCPST",
                                "type": "Element",
                                "namespace": "http://www.portalfiscal.inf.br/nfe",
                                "white_space": "preserve",
                                "pattern": r"^(?:0|0\.[0-9]{2}|[1-9]{1}[0-9]{0,12}(\.[0-9]{2})?)$",
                            },
                        )
                        p_cred_sn: str = field(
                            metadata={
                                "name": "pCredSN",
                                "type": "Element",
                                "namespace": "http://www.portalfiscal.inf.br/nfe",
                                "white_space": "preserve",
                                "pattern": r"^(?:0|0\.[0-9]{2,4}|[1-9]{1}[0-9]{0,2}(\.[0-9]{2,4})?)$",
                            }
                        )
                        v_cred_icmssn: str = field(
                            metadata={
                                "name": "vCredICMSSN",
                                "type": "Element",
                                "namespace": "http://www.portalfiscal.inf.br/nfe",
                                "white_space": "preserve",
                                "pattern": r"^(?:0|0\.[0-9]{2}|[1-9]{1}[0-9]{0,12}(\.[0-9]{2})?)$",
                            }
                        )

                    @dataclass(kw_only=True)
                    class ICMSSN202:
                        """
                        :ivar orig: Origem da mercadoria: 0 – Nacional;
                            1 – Estrangeira – Importação direta; 2 –
                            Estrangeira – Adquirida no mercado interno.
                            (v2.0)
                        :ivar csosn: 202- Tributada pelo Simples
                            Nacional sem permissão de crédito e com
                            cobrança do ICMS por Substituição
                            Tributária; 203-  Isenção do ICMS nos
                            Simples Nacional para faixa de receita bruta
                            e com cobrança do ICMS por Substituição
                            Tributária (v.2.0)
                        :ivar mod_bcst: Modalidade de determinação da BC
                            do ICMS ST: 0 – Preço tabelado ou máximo
                            sugerido; 1 - Lista Negativa (valor); 2 -
                            Lista Positiva (valor); 3 - Lista Neutra
                            (valor); 4 - Margem Valor Agregado (%); 5 -
                            Pauta (valor). (v2.0) 6 - Valor da Operação
                        :ivar p_mvast: Percentual da Margem de Valor
                            Adicionado ICMS ST (v2.0)
                        :ivar p_red_bcst: Percentual de redução da BC
                            ICMS ST  (v2.0)
                        :ivar v_bcst: Valor da BC do ICMS ST (v2.0)
                        :ivar p_icmsst: Alíquota do ICMS ST (v2.0)
                        :ivar v_icmsst: Valor do ICMS ST (v2.0)
                        :ivar v_bcfcpst: Valor da Base de cálculo do
                            FCP.
                        :ivar p_fcpst: Percentual de FCP retido por
                            substituição tributária.
                        :ivar v_fcpst: Valor do FCP retido por
                            substituição tributária.
                        """

                        orig: Torig = field(
                            metadata={
                                "type": "Element",
                                "namespace": "http://www.portalfiscal.inf.br/nfe",
                            }
                        )
                        csosn: ICMSSN202CSOSN = field(
                            metadata={
                                "name": "CSOSN",
                                "type": "Element",
                                "namespace": "http://www.portalfiscal.inf.br/nfe",
                                "white_space": "preserve",
                            }
                        )
                        mod_bcst: ICMSSN202modBCST = field(
                            metadata={
                                "name": "modBCST",
                                "type": "Element",
                                "namespace": "http://www.portalfiscal.inf.br/nfe",
                                "white_space": "preserve",
                            }
                        )
                        p_mvast: str | None = field(
                            default=None,
                            metadata={
                                "name": "pMVAST",
                                "type": "Element",
                                "namespace": "http://www.portalfiscal.inf.br/nfe",
                                "white_space": "preserve",
                                "pattern": r"^(?:0\.[0-9]{2,4}|[1-9]{1}[0-9]{0,2}(\.[0-9]{2,4})?)$",
                            },
                        )
                        p_red_bcst: str | None = field(
                            default=None,
                            metadata={
                                "name": "pRedBCST",
                                "type": "Element",
                                "namespace": "http://www.portalfiscal.inf.br/nfe",
                                "white_space": "preserve",
                                "pattern": r"^(?:0\.[0-9]{2,4}|[1-9]{1}[0-9]{0,2}(\.[0-9]{2,4})?)$",
                            },
                        )
                        v_bcst: str = field(
                            metadata={
                                "name": "vBCST",
                                "type": "Element",
                                "namespace": "http://www.portalfiscal.inf.br/nfe",
                                "white_space": "preserve",
                                "pattern": r"^(?:0|0\.[0-9]{2}|[1-9]{1}[0-9]{0,12}(\.[0-9]{2})?)$",
                            }
                        )
                        p_icmsst: str = field(
                            metadata={
                                "name": "pICMSST",
                                "type": "Element",
                                "namespace": "http://www.portalfiscal.inf.br/nfe",
                                "white_space": "preserve",
                                "pattern": r"^(?:0|0\.[0-9]{2,4}|[1-9]{1}[0-9]{0,2}(\.[0-9]{2,4})?)$",
                            }
                        )
                        v_icmsst: str = field(
                            metadata={
                                "name": "vICMSST",
                                "type": "Element",
                                "namespace": "http://www.portalfiscal.inf.br/nfe",
                                "white_space": "preserve",
                                "pattern": r"^(?:0|0\.[0-9]{2}|[1-9]{1}[0-9]{0,12}(\.[0-9]{2})?)$",
                            }
                        )
                        v_bcfcpst: str | None = field(
                            default=None,
                            metadata={
                                "name": "vBCFCPST",
                                "type": "Element",
                                "namespace": "http://www.portalfiscal.inf.br/nfe",
                                "white_space": "preserve",
                                "pattern": r"^(?:0|0\.[0-9]{2}|[1-9]{1}[0-9]{0,12}(\.[0-9]{2})?)$",
                            },
                        )
                        p_fcpst: str | None = field(
                            default=None,
                            metadata={
                                "name": "pFCPST",
                                "type": "Element",
                                "namespace": "http://www.portalfiscal.inf.br/nfe",
                                "white_space": "preserve",
                                "pattern": r"^(?:0\.[0-9]{2,4}|[1-9]{1}[0-9]{0,2}(\.[0-9]{2,4})?)$",
                            },
                        )
                        v_fcpst: str | None = field(
                            default=None,
                            metadata={
                                "name": "vFCPST",
                                "type": "Element",
                                "namespace": "http://www.portalfiscal.inf.br/nfe",
                                "white_space": "preserve",
                                "pattern": r"^(?:0|0\.[0-9]{2}|[1-9]{1}[0-9]{0,12}(\.[0-9]{2})?)$",
                            },
                        )

                    @dataclass(kw_only=True)
                    class ICMSSN500:
                        """
                        :ivar orig: origem da mercadoria: 0 - Nacional 1
                            - Estrangeira - Importação direta 2 -
                            Estrangeira - Adquirida no mercado interno
                        :ivar csosn: 500 – ICMS cobrado anterirmente por
                            substituição tributária (substituído) ou por
                            antecipação (v.2.0)
                        :ivar v_bcstret: Valor da BC do ICMS ST retido
                            anteriormente (v2.0)
                        :ivar p_st: Aliquota suportada pelo consumidor
                            final.
                        :ivar v_icmssubstituto: Valor do ICMS próprio do
                            substituto
                        :ivar v_icmsstret: Valor do ICMS ST retido
                            anteriormente  (v2.0)
                        :ivar v_bcfcpstret: Valor da Base de cálculo do
                            FCP retido anteriormente.
                        :ivar p_fcpstret: Percentual de FCP retido
                            anteriormente por substituição tributária.
                        :ivar v_fcpstret: Valor do FCP retido por
                            substituição tributária.
                        :ivar p_red_bcefet: Percentual de redução da
                            base de cálculo efetiva.
                        :ivar v_bcefet: Valor da base de cálculo
                            efetiva.
                        :ivar p_icmsefet: Alíquota do ICMS efetiva.
                        :ivar v_icmsefet: Valor do ICMS efetivo.
                        """

                        orig: Torig = field(
                            metadata={
                                "type": "Element",
                                "namespace": "http://www.portalfiscal.inf.br/nfe",
                            }
                        )
                        csosn: ICMSSN500CSOSN = field(
                            metadata={
                                "name": "CSOSN",
                                "type": "Element",
                                "namespace": "http://www.portalfiscal.inf.br/nfe",
                                "white_space": "preserve",
                            }
                        )
                        v_bcstret: str | None = field(
                            default=None,
                            metadata={
                                "name": "vBCSTRet",
                                "type": "Element",
                                "namespace": "http://www.portalfiscal.inf.br/nfe",
                                "white_space": "preserve",
                                "pattern": r"^(?:0|0\.[0-9]{2}|[1-9]{1}[0-9]{0,12}(\.[0-9]{2})?)$",
                            },
                        )
                        p_st: str | None = field(
                            default=None,
                            metadata={
                                "name": "pST",
                                "type": "Element",
                                "namespace": "http://www.portalfiscal.inf.br/nfe",
                                "white_space": "preserve",
                                "pattern": r"^(?:0\.[0-9]{2,4}|[1-9]{1}[0-9]{0,2}(\.[0-9]{2,4})?)$",
                            },
                        )
                        v_icmssubstituto: str | None = field(
                            default=None,
                            metadata={
                                "name": "vICMSSubstituto",
                                "type": "Element",
                                "namespace": "http://www.portalfiscal.inf.br/nfe",
                                "white_space": "preserve",
                                "pattern": r"^(?:0|0\.[0-9]{2}|[1-9]{1}[0-9]{0,12}(\.[0-9]{2})?)$",
                            },
                        )
                        v_icmsstret: str | None = field(
                            default=None,
                            metadata={
                                "name": "vICMSSTRet",
                                "type": "Element",
                                "namespace": "http://www.portalfiscal.inf.br/nfe",
                                "white_space": "preserve",
                                "pattern": r"^(?:0|0\.[0-9]{2}|[1-9]{1}[0-9]{0,12}(\.[0-9]{2})?)$",
                            },
                        )
                        v_bcfcpstret: str | None = field(
                            default=None,
                            metadata={
                                "name": "vBCFCPSTRet",
                                "type": "Element",
                                "namespace": "http://www.portalfiscal.inf.br/nfe",
                                "white_space": "preserve",
                                "pattern": r"^(?:0|0\.[0-9]{2}|[1-9]{1}[0-9]{0,12}(\.[0-9]{2})?)$",
                            },
                        )
                        p_fcpstret: str | None = field(
                            default=None,
                            metadata={
                                "name": "pFCPSTRet",
                                "type": "Element",
                                "namespace": "http://www.portalfiscal.inf.br/nfe",
                                "white_space": "preserve",
                                "pattern": r"^(?:0\.[0-9]{2,4}|[1-9]{1}[0-9]{0,2}(\.[0-9]{2,4})?)$",
                            },
                        )
                        v_fcpstret: str | None = field(
                            default=None,
                            metadata={
                                "name": "vFCPSTRet",
                                "type": "Element",
                                "namespace": "http://www.portalfiscal.inf.br/nfe",
                                "white_space": "preserve",
                                "pattern": r"^(?:0|0\.[0-9]{2}|[1-9]{1}[0-9]{0,12}(\.[0-9]{2})?)$",
                            },
                        )
                        p_red_bcefet: str | None = field(
                            default=None,
                            metadata={
                                "name": "pRedBCEfet",
                                "type": "Element",
                                "namespace": "http://www.portalfiscal.inf.br/nfe",
                                "white_space": "preserve",
                                "pattern": r"^(?:0\.[0-9]{2,4}|[1-9]{1}[0-9]{0,2}(\.[0-9]{2,4})?)$",
                            },
                        )
                        v_bcefet: str | None = field(
                            default=None,
                            metadata={
                                "name": "vBCEfet",
                                "type": "Element",
                                "namespace": "http://www.portalfiscal.inf.br/nfe",
                                "white_space": "preserve",
                                "pattern": r"^(?:0|0\.[0-9]{2}|[1-9]{1}[0-9]{0,12}(\.[0-9]{2})?)$",
                            },
                        )
                        p_icmsefet: str | None = field(
                            default=None,
                            metadata={
                                "name": "pICMSEfet",
                                "type": "Element",
                                "namespace": "http://www.portalfiscal.inf.br/nfe",
                                "white_space": "preserve",
                                "pattern": r"^(?:0\.[0-9]{2,4}|[1-9]{1}[0-9]{0,2}(\.[0-9]{2,4})?)$",
                            },
                        )
                        v_icmsefet: str | None = field(
                            default=None,
                            metadata={
                                "name": "vICMSEfet",
                                "type": "Element",
                                "namespace": "http://www.portalfiscal.inf.br/nfe",
                                "white_space": "preserve",
                                "pattern": r"^(?:0|0\.[0-9]{2}|[1-9]{1}[0-9]{0,12}(\.[0-9]{2})?)$",
                            },
                        )

                    @dataclass(kw_only=True)
                    class ICMSSN900:
                        """
                        :ivar orig: origem da mercadoria: 0 - Nacional 1
                            - Estrangeira - Importação direta 2 -
                            Estrangeira - Adquirida no mercado interno
                        :ivar csosn: Tributação pelo ICMS 900 -
                            Outros(v2.0)
                        :ivar mod_bc: Modalidade de determinação da BC
                            do ICMS: 0 - Margem Valor Agregado (%); 1 -
                            Pauta (valor); 2 - Preço Tabelado Máximo
                            (valor); 3 - Valor da Operação.
                        :ivar v_bc: Valor da BC do ICMS
                        :ivar p_red_bc: Percentual de redução da BC
                        :ivar p_icms: Alíquota do ICMS
                        :ivar v_icms: Valor do ICMS
                        :ivar mod_bcst: Modalidade de determinação da BC
                            do ICMS ST: 0 – Preço tabelado ou máximo
                            sugerido; 1 - Lista Negativa (valor); 2 -
                            Lista Positiva (valor); 3 - Lista Neutra
                            (valor); 4 - Margem Valor Agregado (%); 5 -
                            Pauta (valor). 6 - Valor da Operação
                        :ivar p_mvast: Percentual da Margem de Valor
                            Adicionado ICMS ST
                        :ivar p_red_bcst: Percentual de redução da BC
                            ICMS ST
                        :ivar v_bcst: Valor da BC do ICMS ST
                        :ivar p_icmsst: Alíquota do ICMS ST
                        :ivar v_icmsst: Valor do ICMS ST
                        :ivar v_bcfcpst: Valor da Base de cálculo do
                            FCP.
                        :ivar p_fcpst: Percentual de FCP retido por
                            substituição tributária.
                        :ivar v_fcpst: Valor do FCP retido por
                            substituição tributária.
                        :ivar p_cred_sn: Alíquota aplicável de cálculo
                            do crédito (Simples Nacional). (v2.0)
                        :ivar v_cred_icmssn: Valor crédito do ICMS que
                            pode ser aproveitado nos termos do art. 23
                            da LC 123 (Simples Nacional) (v2.0)
                        """

                        orig: Torig | None = field(
                            default=None,
                            metadata={
                                "type": "Element",
                                "namespace": "http://www.portalfiscal.inf.br/nfe",
                            },
                        )
                        csosn: ICMSSN900CSOSN = field(
                            metadata={
                                "name": "CSOSN",
                                "type": "Element",
                                "namespace": "http://www.portalfiscal.inf.br/nfe",
                                "white_space": "preserve",
                            }
                        )
                        mod_bc: ICMSSN900modBC | None = field(
                            default=None,
                            metadata={
                                "name": "modBC",
                                "type": "Element",
                                "namespace": "http://www.portalfiscal.inf.br/nfe",
                                "white_space": "preserve",
                            },
                        )
                        v_bc: str | None = field(
                            default=None,
                            metadata={
                                "name": "vBC",
                                "type": "Element",
                                "namespace": "http://www.portalfiscal.inf.br/nfe",
                                "white_space": "preserve",
                                "pattern": r"^(?:0|0\.[0-9]{2}|[1-9]{1}[0-9]{0,12}(\.[0-9]{2})?)$",
                            },
                        )
                        p_red_bc: str | None = field(
                            default=None,
                            metadata={
                                "name": "pRedBC",
                                "type": "Element",
                                "namespace": "http://www.portalfiscal.inf.br/nfe",
                                "white_space": "preserve",
                                "pattern": r"^(?:0\.[0-9]{2,4}|[1-9]{1}[0-9]{0,2}(\.[0-9]{2,4})?)$",
                            },
                        )
                        p_icms: str | None = field(
                            default=None,
                            metadata={
                                "name": "pICMS",
                                "type": "Element",
                                "namespace": "http://www.portalfiscal.inf.br/nfe",
                                "white_space": "preserve",
                                "pattern": r"^(?:0|0\.[0-9]{2,4}|[1-9]{1}[0-9]{0,2}(\.[0-9]{2,4})?)$",
                            },
                        )
                        v_icms: str | None = field(
                            default=None,
                            metadata={
                                "name": "vICMS",
                                "type": "Element",
                                "namespace": "http://www.portalfiscal.inf.br/nfe",
                                "white_space": "preserve",
                                "pattern": r"^(?:0|0\.[0-9]{2}|[1-9]{1}[0-9]{0,12}(\.[0-9]{2})?)$",
                            },
                        )
                        mod_bcst: ICMSSN900modBCST | None = field(
                            default=None,
                            metadata={
                                "name": "modBCST",
                                "type": "Element",
                                "namespace": "http://www.portalfiscal.inf.br/nfe",
                                "white_space": "preserve",
                            },
                        )
                        p_mvast: str | None = field(
                            default=None,
                            metadata={
                                "name": "pMVAST",
                                "type": "Element",
                                "namespace": "http://www.portalfiscal.inf.br/nfe",
                                "white_space": "preserve",
                                "pattern": r"^(?:0\.[0-9]{2,4}|[1-9]{1}[0-9]{0,2}(\.[0-9]{2,4})?)$",
                            },
                        )
                        p_red_bcst: str | None = field(
                            default=None,
                            metadata={
                                "name": "pRedBCST",
                                "type": "Element",
                                "namespace": "http://www.portalfiscal.inf.br/nfe",
                                "white_space": "preserve",
                                "pattern": r"^(?:0\.[0-9]{2,4}|[1-9]{1}[0-9]{0,2}(\.[0-9]{2,4})?)$",
                            },
                        )
                        v_bcst: str | None = field(
                            default=None,
                            metadata={
                                "name": "vBCST",
                                "type": "Element",
                                "namespace": "http://www.portalfiscal.inf.br/nfe",
                                "white_space": "preserve",
                                "pattern": r"^(?:0|0\.[0-9]{2}|[1-9]{1}[0-9]{0,12}(\.[0-9]{2})?)$",
                            },
                        )
                        p_icmsst: str | None = field(
                            default=None,
                            metadata={
                                "name": "pICMSST",
                                "type": "Element",
                                "namespace": "http://www.portalfiscal.inf.br/nfe",
                                "white_space": "preserve",
                                "pattern": r"^(?:0|0\.[0-9]{2,4}|[1-9]{1}[0-9]{0,2}(\.[0-9]{2,4})?)$",
                            },
                        )
                        v_icmsst: str | None = field(
                            default=None,
                            metadata={
                                "name": "vICMSST",
                                "type": "Element",
                                "namespace": "http://www.portalfiscal.inf.br/nfe",
                                "white_space": "preserve",
                                "pattern": r"^(?:0|0\.[0-9]{2}|[1-9]{1}[0-9]{0,12}(\.[0-9]{2})?)$",
                            },
                        )
                        v_bcfcpst: str | None = field(
                            default=None,
                            metadata={
                                "name": "vBCFCPST",
                                "type": "Element",
                                "namespace": "http://www.portalfiscal.inf.br/nfe",
                                "white_space": "preserve",
                                "pattern": r"^(?:0|0\.[0-9]{2}|[1-9]{1}[0-9]{0,12}(\.[0-9]{2})?)$",
                            },
                        )
                        p_fcpst: str | None = field(
                            default=None,
                            metadata={
                                "name": "pFCPST",
                                "type": "Element",
                                "namespace": "http://www.portalfiscal.inf.br/nfe",
                                "white_space": "preserve",
                                "pattern": r"^(?:0\.[0-9]{2,4}|[1-9]{1}[0-9]{0,2}(\.[0-9]{2,4})?)$",
                            },
                        )
                        v_fcpst: str | None = field(
                            default=None,
                            metadata={
                                "name": "vFCPST",
                                "type": "Element",
                                "namespace": "http://www.portalfiscal.inf.br/nfe",
                                "white_space": "preserve",
                                "pattern": r"^(?:0|0\.[0-9]{2}|[1-9]{1}[0-9]{0,12}(\.[0-9]{2})?)$",
                            },
                        )
                        p_cred_sn: str | None = field(
                            default=None,
                            metadata={
                                "name": "pCredSN",
                                "type": "Element",
                                "namespace": "http://www.portalfiscal.inf.br/nfe",
                                "white_space": "preserve",
                                "pattern": r"^(?:0|0\.[0-9]{2,4}|[1-9]{1}[0-9]{0,2}(\.[0-9]{2,4})?)$",
                            },
                        )
                        v_cred_icmssn: str | None = field(
                            default=None,
                            metadata={
                                "name": "vCredICMSSN",
                                "type": "Element",
                                "namespace": "http://www.portalfiscal.inf.br/nfe",
                                "white_space": "preserve",
                                "pattern": r"^(?:0|0\.[0-9]{2}|[1-9]{1}[0-9]{0,12}(\.[0-9]{2})?)$",
                            },
                        )

                    @dataclass(kw_only=True)
                    class ICMSPrevistoPagtoAntecip:
                        """
                        :ivar v_icmsprevisto: Valor do ICMS que incidirá
                            no momento do fornecimento futuro
                        """

                        v_icmsprevisto: str = field(
                            metadata={
                                "name": "vICMSPrevisto",
                                "type": "Element",
                                "namespace": "http://www.portalfiscal.inf.br/nfe",
                                "white_space": "preserve",
                                "pattern": r"^(?:0|0\.[0-9]{2}|[1-9]{1}[0-9]{0,12}(\.[0-9]{2})?)$",
                            }
                        )

                @dataclass(kw_only=True)
                class II:
                    """
                    :ivar v_bc: Base da BC do Imposto de Importação
                    :ivar v_desp_adu: Valor das despesas aduaneiras
                    :ivar v_ii: Valor do Imposto de Importação
                    :ivar v_iof: Valor do Imposto sobre Operações
                        Financeiras
                    """

                    v_bc: str = field(
                        metadata={
                            "name": "vBC",
                            "type": "Element",
                            "namespace": "http://www.portalfiscal.inf.br/nfe",
                            "white_space": "preserve",
                            "pattern": r"^(?:0|0\.[0-9]{2}|[1-9]{1}[0-9]{0,12}(\.[0-9]{2})?)$",
                        }
                    )
                    v_desp_adu: str = field(
                        metadata={
                            "name": "vDespAdu",
                            "type": "Element",
                            "namespace": "http://www.portalfiscal.inf.br/nfe",
                            "white_space": "preserve",
                            "pattern": r"^(?:0|0\.[0-9]{2}|[1-9]{1}[0-9]{0,12}(\.[0-9]{2})?)$",
                        }
                    )
                    v_ii: str = field(
                        metadata={
                            "name": "vII",
                            "type": "Element",
                            "namespace": "http://www.portalfiscal.inf.br/nfe",
                            "white_space": "preserve",
                            "pattern": r"^(?:0|0\.[0-9]{2}|[1-9]{1}[0-9]{0,12}(\.[0-9]{2})?)$",
                        }
                    )
                    v_iof: str = field(
                        metadata={
                            "name": "vIOF",
                            "type": "Element",
                            "namespace": "http://www.portalfiscal.inf.br/nfe",
                            "white_space": "preserve",
                            "pattern": r"^(?:0|0\.[0-9]{2}|[1-9]{1}[0-9]{0,12}(\.[0-9]{2})?)$",
                        }
                    )

                @dataclass(kw_only=True)
                class ISSQN:
                    """
                    :ivar v_bc: Valor da BC do ISSQN
                    :ivar v_aliq: Alíquota do ISSQN
                    :ivar v_issqn: Valor da do ISSQN
                    :ivar c_mun_fg: Informar o município de ocorrência
                        do fato gerador do ISSQN. Utilizar a Tabela do
                        IBGE (Anexo VII - Tabela de UF, Município e
                        País). “Atenção, não vincular com os campos B12,
                        C10 ou E10” v2.0
                    :ivar c_list_serv: Informar o Item da lista de
                        serviços da LC 116/03 em que se classifica o
                        serviço.
                    :ivar v_deducao: Valor dedução para redução da base
                        de cálculo
                    :ivar v_outro: Valor outras retenções
                    :ivar v_desc_incond: Valor desconto incondicionado
                    :ivar v_desc_cond: Valor desconto condicionado
                    :ivar v_issret: Valor Retenção ISS
                    :ivar ind_iss: Exibilidade do ISS:1-Exigível;2-Não
                        incidente;3-Isenção;4-Exportação;5-Imunidade;6-Exig.Susp.
                        Judicial;7-Exig.Susp. ADM
                    :ivar c_servico: Código do serviço prestado dentro
                        do município
                    :ivar c_mun: Código do Município de Incidência do
                        Imposto
                    :ivar c_pais: Código de Pais
                    :ivar n_processo: Número do Processo administrativo
                        ou judicial de suspenção do processo
                    :ivar ind_incentivo: Indicador de Incentivo Fiscal.
                        1=Sim; 2=Não
                    """

                    v_bc: str = field(
                        metadata={
                            "name": "vBC",
                            "type": "Element",
                            "namespace": "http://www.portalfiscal.inf.br/nfe",
                            "white_space": "preserve",
                            "pattern": r"^(?:0|0\.[0-9]{2}|[1-9]{1}[0-9]{0,12}(\.[0-9]{2})?)$",
                        }
                    )
                    v_aliq: str = field(
                        metadata={
                            "name": "vAliq",
                            "type": "Element",
                            "namespace": "http://www.portalfiscal.inf.br/nfe",
                            "white_space": "preserve",
                            "pattern": r"^(?:0|0\.[0-9]{2,4}|[1-9]{1}[0-9]{0,2}(\.[0-9]{2,4})?)$",
                        }
                    )
                    v_issqn: str = field(
                        metadata={
                            "name": "vISSQN",
                            "type": "Element",
                            "namespace": "http://www.portalfiscal.inf.br/nfe",
                            "white_space": "preserve",
                            "pattern": r"^(?:0|0\.[0-9]{2}|[1-9]{1}[0-9]{0,12}(\.[0-9]{2})?)$",
                        }
                    )
                    c_mun_fg: str = field(
                        metadata={
                            "name": "cMunFG",
                            "type": "Element",
                            "namespace": "http://www.portalfiscal.inf.br/nfe",
                            "white_space": "preserve",
                            "pattern": r"^(?:[0-9]{7})$",
                        }
                    )
                    c_list_serv: str = field(
                        metadata={
                            "name": "cListServ",
                            "type": "Element",
                            "namespace": "http://www.portalfiscal.inf.br/nfe",
                            "white_space": "preserve",
                            "pattern": r"^(?:[0-9]{2}.[0-9]{2})$",
                        }
                    )
                    v_deducao: str | None = field(
                        default=None,
                        metadata={
                            "name": "vDeducao",
                            "type": "Element",
                            "namespace": "http://www.portalfiscal.inf.br/nfe",
                            "white_space": "preserve",
                            "pattern": r"^(?:0\.[0-9]{1}[1-9]{1}|0\.[1-9]{1}[0-9]{1}|[1-9]{1}[0-9]{0,12}(\.[0-9]{2})?)$",
                        },
                    )
                    v_outro: str | None = field(
                        default=None,
                        metadata={
                            "name": "vOutro",
                            "type": "Element",
                            "namespace": "http://www.portalfiscal.inf.br/nfe",
                            "white_space": "preserve",
                            "pattern": r"^(?:0\.[0-9]{1}[1-9]{1}|0\.[1-9]{1}[0-9]{1}|[1-9]{1}[0-9]{0,12}(\.[0-9]{2})?)$",
                        },
                    )
                    v_desc_incond: str | None = field(
                        default=None,
                        metadata={
                            "name": "vDescIncond",
                            "type": "Element",
                            "namespace": "http://www.portalfiscal.inf.br/nfe",
                            "white_space": "preserve",
                            "pattern": r"^(?:0\.[0-9]{1}[1-9]{1}|0\.[1-9]{1}[0-9]{1}|[1-9]{1}[0-9]{0,12}(\.[0-9]{2})?)$",
                        },
                    )
                    v_desc_cond: str | None = field(
                        default=None,
                        metadata={
                            "name": "vDescCond",
                            "type": "Element",
                            "namespace": "http://www.portalfiscal.inf.br/nfe",
                            "white_space": "preserve",
                            "pattern": r"^(?:0\.[0-9]{1}[1-9]{1}|0\.[1-9]{1}[0-9]{1}|[1-9]{1}[0-9]{0,12}(\.[0-9]{2})?)$",
                        },
                    )
                    v_issret: str | None = field(
                        default=None,
                        metadata={
                            "name": "vISSRet",
                            "type": "Element",
                            "namespace": "http://www.portalfiscal.inf.br/nfe",
                            "white_space": "preserve",
                            "pattern": r"^(?:0\.[0-9]{1}[1-9]{1}|0\.[1-9]{1}[0-9]{1}|[1-9]{1}[0-9]{0,12}(\.[0-9]{2})?)$",
                        },
                    )
                    ind_iss: ISSQNindISS = field(
                        metadata={
                            "name": "indISS",
                            "type": "Element",
                            "namespace": "http://www.portalfiscal.inf.br/nfe",
                            "white_space": "preserve",
                        }
                    )
                    c_servico: str | None = field(
                        default=None,
                        metadata={
                            "name": "cServico",
                            "type": "Element",
                            "namespace": "http://www.portalfiscal.inf.br/nfe",
                            "min_length": 1,
                            "max_length": 20,
                            "white_space": "preserve",
                            "pattern": r"^(?:[!-ÿ]{1}[ -ÿ]{0,}[!-ÿ]{1}|[!-ÿ]{1})$",
                        },
                    )
                    c_mun: str | None = field(
                        default=None,
                        metadata={
                            "name": "cMun",
                            "type": "Element",
                            "namespace": "http://www.portalfiscal.inf.br/nfe",
                            "white_space": "preserve",
                            "pattern": r"^(?:[0-9]{7})$",
                        },
                    )
                    c_pais: str | None = field(
                        default=None,
                        metadata={
                            "name": "cPais",
                            "type": "Element",
                            "namespace": "http://www.portalfiscal.inf.br/nfe",
                            "white_space": "preserve",
                            "pattern": r"^(?:[0-9]{1,4})$",
                        },
                    )
                    n_processo: str | None = field(
                        default=None,
                        metadata={
                            "name": "nProcesso",
                            "type": "Element",
                            "namespace": "http://www.portalfiscal.inf.br/nfe",
                            "min_length": 1,
                            "max_length": 30,
                            "white_space": "preserve",
                            "pattern": r"^(?:[!-ÿ]{1}[ -ÿ]{0,}[!-ÿ]{1}|[!-ÿ]{1})$",
                        },
                    )
                    ind_incentivo: ISSQNindIncentivo = field(
                        metadata={
                            "name": "indIncentivo",
                            "type": "Element",
                            "namespace": "http://www.portalfiscal.inf.br/nfe",
                            "white_space": "preserve",
                        }
                    )

            @dataclass(kw_only=True)
            class ImpostoDevol:
                """
                :ivar p_devol: Percentual de mercadoria devolvida
                :ivar ipi: Informação de IPI devolvido
                """

                p_devol: str = field(
                    metadata={
                        "name": "pDevol",
                        "type": "Element",
                        "namespace": "http://www.portalfiscal.inf.br/nfe",
                        "white_space": "preserve",
                        "pattern": r"^(?:0(\.[0-9]{2})?|100(\.00)?|[1-9]{1}[0-9]{0,1}(\.[0-9]{2})?)$",
                    }
                )
                ipi: TNFe.InfNFe.Det.ImpostoDevol.IPI = field(
                    metadata={
                        "name": "IPI",
                        "type": "Element",
                        "namespace": "http://www.portalfiscal.inf.br/nfe",
                    }
                )

                @dataclass(kw_only=True)
                class IPI:
                    """
                    :ivar v_ipidevol: Valor do IPI devolvido
                    """

                    v_ipidevol: str = field(
                        metadata={
                            "name": "vIPIDevol",
                            "type": "Element",
                            "namespace": "http://www.portalfiscal.inf.br/nfe",
                            "white_space": "preserve",
                            "pattern": r"^(?:0|0\.[0-9]{2}|[1-9]{1}[0-9]{0,12}(\.[0-9]{2})?)$",
                        }
                    )

            @dataclass(kw_only=True)
            class ObsItem:
                """
                :ivar obs_cont: Grupo de observações de uso livre (para
                    o item da NF-e)
                :ivar obs_fisco: Grupo de observações de uso livre (para
                    o item da NF-e)
                """

                obs_cont: TNFe.InfNFe.Det.ObsItem.ObsCont | None = field(
                    default=None,
                    metadata={
                        "name": "obsCont",
                        "type": "Element",
                        "namespace": "http://www.portalfiscal.inf.br/nfe",
                    },
                )
                obs_fisco: TNFe.InfNFe.Det.ObsItem.ObsFisco | None = field(
                    default=None,
                    metadata={
                        "name": "obsFisco",
                        "type": "Element",
                        "namespace": "http://www.portalfiscal.inf.br/nfe",
                    },
                )

                @dataclass(kw_only=True)
                class ObsCont:
                    x_texto: str = field(
                        metadata={
                            "name": "xTexto",
                            "type": "Element",
                            "namespace": "http://www.portalfiscal.inf.br/nfe",
                            "min_length": 1,
                            "max_length": 60,
                            "white_space": "preserve",
                            "pattern": r"^(?:[!-ÿ]{1}[ -ÿ]{0,}[!-ÿ]{1}|[!-ÿ]{1})$",
                        }
                    )
                    x_campo: str = field(
                        metadata={
                            "name": "xCampo",
                            "type": "Attribute",
                            "min_length": 1,
                            "max_length": 20,
                            "white_space": "preserve",
                            "pattern": r"^(?:[!-ÿ]{1}[ -ÿ]{0,}[!-ÿ]{1}|[!-ÿ]{1})$",
                        }
                    )

                @dataclass(kw_only=True)
                class ObsFisco:
                    x_texto: str = field(
                        metadata={
                            "name": "xTexto",
                            "type": "Element",
                            "namespace": "http://www.portalfiscal.inf.br/nfe",
                            "min_length": 1,
                            "max_length": 60,
                            "white_space": "preserve",
                            "pattern": r"^(?:[!-ÿ]{1}[ -ÿ]{0,}[!-ÿ]{1}|[!-ÿ]{1})$",
                        }
                    )
                    x_campo: str = field(
                        metadata={
                            "name": "xCampo",
                            "type": "Attribute",
                            "min_length": 1,
                            "max_length": 20,
                            "white_space": "preserve",
                            "pattern": r"^(?:[!-ÿ]{1}[ -ÿ]{0,}[!-ÿ]{1}|[!-ÿ]{1})$",
                        }
                    )

            @dataclass(kw_only=True)
            class DFeReferenciado:
                """
                :ivar chave_acesso: Chave de Acesso do DFe referenciado
                :ivar n_item: Número do item do documento referenciado.
                    Corresponde ao atributo nItem do elemento det do
                    documento original.
                """

                chave_acesso: str = field(
                    metadata={
                        "name": "chaveAcesso",
                        "type": "Element",
                        "namespace": "http://www.portalfiscal.inf.br/nfe",
                        "max_length": 44,
                        "white_space": "preserve",
                        "pattern": r"^(?:[0-9]{6}[0-9A-Z]{12}[0-9]{26})$",
                    }
                )
                n_item: str | None = field(
                    default=None,
                    metadata={
                        "name": "nItem",
                        "type": "Element",
                        "namespace": "http://www.portalfiscal.inf.br/nfe",
                        "white_space": "preserve",
                        "pattern": r"^(?:[1-9]{1}[0-9]{0,1}|[1-8]{1}[0-9]{2}|[9]{1}[0-8]{1}[0-9]{1}|[9]{1}[9]{1}[0]{1})$",
                    },
                )

        @dataclass(kw_only=True)
        class Total:
            """
            :ivar v_prod_liq_tot: Valor Total Líquido dos Produtos ou
                Serviços (sem tributos)
            :ivar icmstot: Totais referentes ao ICMS
            :ivar issqntot: Totais referentes ao ISSQN
            :ivar ret_trib: Retenção de Tributos Federais
            :ivar istot: Valores totais da NF com Imposto Seletivo
            :ivar ibscbstot: Valores totais da NF com IBS / CBS
            :ivar v_nftot: Valor Total da NF considerando os impostos
                por fora IBS, CBS e IS
            """

            v_prod_liq_tot: str | None = field(
                default=None,
                metadata={
                    "name": "vProdLiqTot",
                    "type": "Element",
                    "namespace": "http://www.portalfiscal.inf.br/nfe",
                    "white_space": "preserve",
                    "pattern": r"^(?:0|0\.[0-9]{2}|[1-9]{1}[0-9]{0,12}(\.[0-9]{2})?)$",
                },
            )
            icmstot: TNFe.InfNFe.Total.ICMSTot = field(
                metadata={
                    "name": "ICMSTot",
                    "type": "Element",
                    "namespace": "http://www.portalfiscal.inf.br/nfe",
                }
            )
            issqntot: TNFe.InfNFe.Total.ISSQNtot | None = field(
                default=None,
                metadata={
                    "name": "ISSQNtot",
                    "type": "Element",
                    "namespace": "http://www.portalfiscal.inf.br/nfe",
                },
            )
            ret_trib: TNFe.InfNFe.Total.RetTrib | None = field(
                default=None,
                metadata={
                    "name": "retTrib",
                    "type": "Element",
                    "namespace": "http://www.portalfiscal.inf.br/nfe",
                },
            )
            istot: TISTot | None = field(
                default=None,
                metadata={
                    "name": "ISTot",
                    "type": "Element",
                    "namespace": "http://www.portalfiscal.inf.br/nfe",
                },
            )
            ibscbstot: TIBSCBSMonoTot | None = field(
                default=None,
                metadata={
                    "name": "IBSCBSTot",
                    "type": "Element",
                    "namespace": "http://www.portalfiscal.inf.br/nfe",
                },
            )
            v_nftot: str | None = field(
                default=None,
                metadata={
                    "name": "vNFTot",
                    "type": "Element",
                    "namespace": "http://www.portalfiscal.inf.br/nfe",
                    "white_space": "preserve",
                    "pattern": r"^(?:0|0\.[0-9]{2}|[1-9]{1}[0-9]{0,12}(\.[0-9]{2})?)$",
                },
            )

            @dataclass(kw_only=True)
            class ICMSTot:
                """
                :ivar v_bc: BC do ICMS
                :ivar v_icms: Valor Total do ICMS
                :ivar v_icmsdeson: Valor Total do ICMS desonerado
                :ivar v_fcpufdest: Valor total do ICMS relativo ao Fundo
                    de Combate à Pobreza (FCP) para a UF de destino.
                :ivar v_icmsufdest: Valor total do ICMS de partilha para
                    a UF do destinatário
                :ivar v_icmsufremet: Valor total do ICMS de partilha
                    para a UF do remetente
                :ivar v_fcp: Valor Total do FCP (Fundo de Combate à
                    Pobreza).
                :ivar v_bcst: BC do ICMS ST
                :ivar v_st: Valor Total do ICMS ST
                :ivar v_fcpst: Valor Total do FCP (Fundo de Combate à
                    Pobreza) retido por substituição tributária.
                :ivar v_fcpstret: Valor Total do FCP (Fundo de Combate à
                    Pobreza) retido anteriormente por substituição
                    tributária.
                :ivar q_bcmono: Valor total da quantidade tributada do
                    ICMS monofásico próprio
                :ivar v_icmsmono: Valor total do ICMS monofásico próprio
                :ivar q_bcmono_reten: Valor total da quantidade
                    tributada do ICMS monofásico sujeito a retenção
                :ivar v_icmsmono_reten: Valor total do ICMS monofásico
                    sujeito a retenção
                :ivar q_bcmono_ret: Valor total da quantidade tributada
                    do ICMS monofásico retido anteriormente
                :ivar v_icmsmono_ret: Valor do ICMS monofásico retido
                    anteriormente
                :ivar v_prod: Valor Total dos produtos e serviços
                :ivar v_frete: Valor Total do Frete
                :ivar v_seg: Valor Total do Seguro
                :ivar v_desc: Valor Total do Desconto
                :ivar v_ii: Valor Total do II
                :ivar v_ipi: Valor Total do IPI
                :ivar v_ipidevol: Valor Total do IPI devolvido. Deve ser
                    informado quando preenchido o Grupo Tributos
                    Devolvidos na emissão de nota finNFe=4 (devolução)
                    nas operações com não contribuintes do IPI.
                    Corresponde ao total da soma dos campos id: UA04.
                :ivar v_pis: Valor do PIS
                :ivar v_cofins: Valor do COFINS
                :ivar v_outro: Outras Despesas acessórias
                :ivar v_nf: Valor Total da NF-e
                :ivar v_tot_trib: Valor estimado total de impostos
                    federais, estaduais e municipais
                """

                v_bc: str = field(
                    metadata={
                        "name": "vBC",
                        "type": "Element",
                        "namespace": "http://www.portalfiscal.inf.br/nfe",
                        "white_space": "preserve",
                        "pattern": r"^(?:0|0\.[0-9]{2}|[1-9]{1}[0-9]{0,12}(\.[0-9]{2})?)$",
                    }
                )
                v_icms: str = field(
                    metadata={
                        "name": "vICMS",
                        "type": "Element",
                        "namespace": "http://www.portalfiscal.inf.br/nfe",
                        "white_space": "preserve",
                        "pattern": r"^(?:0|0\.[0-9]{2}|[1-9]{1}[0-9]{0,12}(\.[0-9]{2})?)$",
                    }
                )
                v_icmsdeson: str = field(
                    metadata={
                        "name": "vICMSDeson",
                        "type": "Element",
                        "namespace": "http://www.portalfiscal.inf.br/nfe",
                        "white_space": "preserve",
                        "pattern": r"^(?:0|0\.[0-9]{2}|[1-9]{1}[0-9]{0,12}(\.[0-9]{2})?)$",
                    }
                )
                v_fcpufdest: str | None = field(
                    default=None,
                    metadata={
                        "name": "vFCPUFDest",
                        "type": "Element",
                        "namespace": "http://www.portalfiscal.inf.br/nfe",
                        "white_space": "preserve",
                        "pattern": r"^(?:0|0\.[0-9]{2}|[1-9]{1}[0-9]{0,12}(\.[0-9]{2})?)$",
                    },
                )
                v_icmsufdest: str | None = field(
                    default=None,
                    metadata={
                        "name": "vICMSUFDest",
                        "type": "Element",
                        "namespace": "http://www.portalfiscal.inf.br/nfe",
                        "white_space": "preserve",
                        "pattern": r"^(?:0|0\.[0-9]{2}|[1-9]{1}[0-9]{0,12}(\.[0-9]{2})?)$",
                    },
                )
                v_icmsufremet: str | None = field(
                    default=None,
                    metadata={
                        "name": "vICMSUFRemet",
                        "type": "Element",
                        "namespace": "http://www.portalfiscal.inf.br/nfe",
                        "white_space": "preserve",
                        "pattern": r"^(?:0|0\.[0-9]{2}|[1-9]{1}[0-9]{0,12}(\.[0-9]{2})?)$",
                    },
                )
                v_fcp: str = field(
                    metadata={
                        "name": "vFCP",
                        "type": "Element",
                        "namespace": "http://www.portalfiscal.inf.br/nfe",
                        "white_space": "preserve",
                        "pattern": r"^(?:0|0\.[0-9]{2}|[1-9]{1}[0-9]{0,12}(\.[0-9]{2})?)$",
                    }
                )
                v_bcst: str = field(
                    metadata={
                        "name": "vBCST",
                        "type": "Element",
                        "namespace": "http://www.portalfiscal.inf.br/nfe",
                        "white_space": "preserve",
                        "pattern": r"^(?:0|0\.[0-9]{2}|[1-9]{1}[0-9]{0,12}(\.[0-9]{2})?)$",
                    }
                )
                v_st: str = field(
                    metadata={
                        "name": "vST",
                        "type": "Element",
                        "namespace": "http://www.portalfiscal.inf.br/nfe",
                        "white_space": "preserve",
                        "pattern": r"^(?:0|0\.[0-9]{2}|[1-9]{1}[0-9]{0,12}(\.[0-9]{2})?)$",
                    }
                )
                v_fcpst: str = field(
                    metadata={
                        "name": "vFCPST",
                        "type": "Element",
                        "namespace": "http://www.portalfiscal.inf.br/nfe",
                        "white_space": "preserve",
                        "pattern": r"^(?:0|0\.[0-9]{2}|[1-9]{1}[0-9]{0,12}(\.[0-9]{2})?)$",
                    }
                )
                v_fcpstret: str = field(
                    metadata={
                        "name": "vFCPSTRet",
                        "type": "Element",
                        "namespace": "http://www.portalfiscal.inf.br/nfe",
                        "white_space": "preserve",
                        "pattern": r"^(?:0|0\.[0-9]{2}|[1-9]{1}[0-9]{0,12}(\.[0-9]{2})?)$",
                    }
                )
                q_bcmono: str | None = field(
                    default=None,
                    metadata={
                        "name": "qBCMono",
                        "type": "Element",
                        "namespace": "http://www.portalfiscal.inf.br/nfe",
                        "white_space": "preserve",
                        "pattern": r"^(?:0|0\.[0-9]{2}|[1-9]{1}[0-9]{0,12}(\.[0-9]{2})?)$",
                    },
                )
                v_icmsmono: str | None = field(
                    default=None,
                    metadata={
                        "name": "vICMSMono",
                        "type": "Element",
                        "namespace": "http://www.portalfiscal.inf.br/nfe",
                        "white_space": "preserve",
                        "pattern": r"^(?:0|0\.[0-9]{2}|[1-9]{1}[0-9]{0,12}(\.[0-9]{2})?)$",
                    },
                )
                q_bcmono_reten: str | None = field(
                    default=None,
                    metadata={
                        "name": "qBCMonoReten",
                        "type": "Element",
                        "namespace": "http://www.portalfiscal.inf.br/nfe",
                        "white_space": "preserve",
                        "pattern": r"^(?:0|0\.[0-9]{2}|[1-9]{1}[0-9]{0,12}(\.[0-9]{2})?)$",
                    },
                )
                v_icmsmono_reten: str | None = field(
                    default=None,
                    metadata={
                        "name": "vICMSMonoReten",
                        "type": "Element",
                        "namespace": "http://www.portalfiscal.inf.br/nfe",
                        "white_space": "preserve",
                        "pattern": r"^(?:0|0\.[0-9]{2}|[1-9]{1}[0-9]{0,12}(\.[0-9]{2})?)$",
                    },
                )
                q_bcmono_ret: str | None = field(
                    default=None,
                    metadata={
                        "name": "qBCMonoRet",
                        "type": "Element",
                        "namespace": "http://www.portalfiscal.inf.br/nfe",
                        "white_space": "preserve",
                        "pattern": r"^(?:0|0\.[0-9]{2}|[1-9]{1}[0-9]{0,12}(\.[0-9]{2})?)$",
                    },
                )
                v_icmsmono_ret: str | None = field(
                    default=None,
                    metadata={
                        "name": "vICMSMonoRet",
                        "type": "Element",
                        "namespace": "http://www.portalfiscal.inf.br/nfe",
                        "white_space": "preserve",
                        "pattern": r"^(?:0|0\.[0-9]{2}|[1-9]{1}[0-9]{0,12}(\.[0-9]{2})?)$",
                    },
                )
                v_prod: str = field(
                    metadata={
                        "name": "vProd",
                        "type": "Element",
                        "namespace": "http://www.portalfiscal.inf.br/nfe",
                        "white_space": "preserve",
                        "pattern": r"^(?:0|0\.[0-9]{2}|[1-9]{1}[0-9]{0,12}(\.[0-9]{2})?)$",
                    }
                )
                v_frete: str = field(
                    metadata={
                        "name": "vFrete",
                        "type": "Element",
                        "namespace": "http://www.portalfiscal.inf.br/nfe",
                        "white_space": "preserve",
                        "pattern": r"^(?:0|0\.[0-9]{2}|[1-9]{1}[0-9]{0,12}(\.[0-9]{2})?)$",
                    }
                )
                v_seg: str = field(
                    metadata={
                        "name": "vSeg",
                        "type": "Element",
                        "namespace": "http://www.portalfiscal.inf.br/nfe",
                        "white_space": "preserve",
                        "pattern": r"^(?:0|0\.[0-9]{2}|[1-9]{1}[0-9]{0,12}(\.[0-9]{2})?)$",
                    }
                )
                v_desc: str = field(
                    metadata={
                        "name": "vDesc",
                        "type": "Element",
                        "namespace": "http://www.portalfiscal.inf.br/nfe",
                        "white_space": "preserve",
                        "pattern": r"^(?:0|0\.[0-9]{2}|[1-9]{1}[0-9]{0,12}(\.[0-9]{2})?)$",
                    }
                )
                v_ii: str = field(
                    metadata={
                        "name": "vII",
                        "type": "Element",
                        "namespace": "http://www.portalfiscal.inf.br/nfe",
                        "white_space": "preserve",
                        "pattern": r"^(?:0|0\.[0-9]{2}|[1-9]{1}[0-9]{0,12}(\.[0-9]{2})?)$",
                    }
                )
                v_ipi: str = field(
                    metadata={
                        "name": "vIPI",
                        "type": "Element",
                        "namespace": "http://www.portalfiscal.inf.br/nfe",
                        "white_space": "preserve",
                        "pattern": r"^(?:0|0\.[0-9]{2}|[1-9]{1}[0-9]{0,12}(\.[0-9]{2})?)$",
                    }
                )
                v_ipidevol: str = field(
                    metadata={
                        "name": "vIPIDevol",
                        "type": "Element",
                        "namespace": "http://www.portalfiscal.inf.br/nfe",
                        "white_space": "preserve",
                        "pattern": r"^(?:0|0\.[0-9]{2}|[1-9]{1}[0-9]{0,12}(\.[0-9]{2})?)$",
                    }
                )
                v_pis: str = field(
                    metadata={
                        "name": "vPIS",
                        "type": "Element",
                        "namespace": "http://www.portalfiscal.inf.br/nfe",
                        "white_space": "preserve",
                        "pattern": r"^(?:0|0\.[0-9]{2}|[1-9]{1}[0-9]{0,12}(\.[0-9]{2})?)$",
                    }
                )
                v_cofins: str = field(
                    metadata={
                        "name": "vCOFINS",
                        "type": "Element",
                        "namespace": "http://www.portalfiscal.inf.br/nfe",
                        "white_space": "preserve",
                        "pattern": r"^(?:0|0\.[0-9]{2}|[1-9]{1}[0-9]{0,12}(\.[0-9]{2})?)$",
                    }
                )
                v_outro: str = field(
                    metadata={
                        "name": "vOutro",
                        "type": "Element",
                        "namespace": "http://www.portalfiscal.inf.br/nfe",
                        "white_space": "preserve",
                        "pattern": r"^(?:0|0\.[0-9]{2}|[1-9]{1}[0-9]{0,12}(\.[0-9]{2})?)$",
                    }
                )
                v_nf: str = field(
                    metadata={
                        "name": "vNF",
                        "type": "Element",
                        "namespace": "http://www.portalfiscal.inf.br/nfe",
                        "white_space": "preserve",
                        "pattern": r"^(?:0|0\.[0-9]{2}|[1-9]{1}[0-9]{0,12}(\.[0-9]{2})?)$",
                    }
                )
                v_tot_trib: str | None = field(
                    default=None,
                    metadata={
                        "name": "vTotTrib",
                        "type": "Element",
                        "namespace": "http://www.portalfiscal.inf.br/nfe",
                        "white_space": "preserve",
                        "pattern": r"^(?:0|0\.[0-9]{2}|[1-9]{1}[0-9]{0,12}(\.[0-9]{2})?)$",
                    },
                )

            @dataclass(kw_only=True)
            class ISSQNtot:
                """
                :ivar v_serv: Valor Total dos Serviços sob não-
                    incidência ou não tributados pelo ICMS
                :ivar v_bc: Base de Cálculo do ISS
                :ivar v_iss: Valor Total do ISS
                :ivar v_pis: Valor do PIS sobre serviços
                :ivar v_cofins: Valor do COFINS sobre serviços
                :ivar d_compet: Data da prestação do serviço  (AAAA-MM-
                    DD)
                :ivar v_deducao: Valor dedução para redução da base de
                    cálculo
                :ivar v_outro: Valor outras retenções
                :ivar v_desc_incond: Valor desconto incondicionado
                :ivar v_desc_cond: Valor desconto condicionado
                :ivar v_issret: Valor Total Retenção ISS
                :ivar c_reg_trib: Código do regime especial de
                    tributação
                """

                v_serv: str | None = field(
                    default=None,
                    metadata={
                        "name": "vServ",
                        "type": "Element",
                        "namespace": "http://www.portalfiscal.inf.br/nfe",
                        "white_space": "preserve",
                        "pattern": r"^(?:0\.[0-9]{1}[1-9]{1}|0\.[1-9]{1}[0-9]{1}|[1-9]{1}[0-9]{0,12}(\.[0-9]{2})?)$",
                    },
                )
                v_bc: str | None = field(
                    default=None,
                    metadata={
                        "name": "vBC",
                        "type": "Element",
                        "namespace": "http://www.portalfiscal.inf.br/nfe",
                        "white_space": "preserve",
                        "pattern": r"^(?:0\.[0-9]{1}[1-9]{1}|0\.[1-9]{1}[0-9]{1}|[1-9]{1}[0-9]{0,12}(\.[0-9]{2})?)$",
                    },
                )
                v_iss: str | None = field(
                    default=None,
                    metadata={
                        "name": "vISS",
                        "type": "Element",
                        "namespace": "http://www.portalfiscal.inf.br/nfe",
                        "white_space": "preserve",
                        "pattern": r"^(?:0\.[0-9]{1}[1-9]{1}|0\.[1-9]{1}[0-9]{1}|[1-9]{1}[0-9]{0,12}(\.[0-9]{2})?)$",
                    },
                )
                v_pis: str | None = field(
                    default=None,
                    metadata={
                        "name": "vPIS",
                        "type": "Element",
                        "namespace": "http://www.portalfiscal.inf.br/nfe",
                        "white_space": "preserve",
                        "pattern": r"^(?:0\.[0-9]{1}[1-9]{1}|0\.[1-9]{1}[0-9]{1}|[1-9]{1}[0-9]{0,12}(\.[0-9]{2})?)$",
                    },
                )
                v_cofins: str | None = field(
                    default=None,
                    metadata={
                        "name": "vCOFINS",
                        "type": "Element",
                        "namespace": "http://www.portalfiscal.inf.br/nfe",
                        "white_space": "preserve",
                        "pattern": r"^(?:0\.[0-9]{1}[1-9]{1}|0\.[1-9]{1}[0-9]{1}|[1-9]{1}[0-9]{0,12}(\.[0-9]{2})?)$",
                    },
                )
                d_compet: str = field(
                    metadata={
                        "name": "dCompet",
                        "type": "Element",
                        "namespace": "http://www.portalfiscal.inf.br/nfe",
                        "white_space": "preserve",
                        "pattern": r"^(?:(((20(([02468][048])|([13579][26]))-02-29))|(20[0-9][0-9])-((((0[1-9])|(1[0-2]))-((0[1-9])|(1\d)|(2[0-8])))|((((0[13578])|(1[02]))-31)|(((0[1,3-9])|(1[0-2]))-(29|30))))))$",
                    }
                )
                v_deducao: str | None = field(
                    default=None,
                    metadata={
                        "name": "vDeducao",
                        "type": "Element",
                        "namespace": "http://www.portalfiscal.inf.br/nfe",
                        "white_space": "preserve",
                        "pattern": r"^(?:0\.[0-9]{1}[1-9]{1}|0\.[1-9]{1}[0-9]{1}|[1-9]{1}[0-9]{0,12}(\.[0-9]{2})?)$",
                    },
                )
                v_outro: str | None = field(
                    default=None,
                    metadata={
                        "name": "vOutro",
                        "type": "Element",
                        "namespace": "http://www.portalfiscal.inf.br/nfe",
                        "white_space": "preserve",
                        "pattern": r"^(?:0\.[0-9]{1}[1-9]{1}|0\.[1-9]{1}[0-9]{1}|[1-9]{1}[0-9]{0,12}(\.[0-9]{2})?)$",
                    },
                )
                v_desc_incond: str | None = field(
                    default=None,
                    metadata={
                        "name": "vDescIncond",
                        "type": "Element",
                        "namespace": "http://www.portalfiscal.inf.br/nfe",
                        "white_space": "preserve",
                        "pattern": r"^(?:0\.[0-9]{1}[1-9]{1}|0\.[1-9]{1}[0-9]{1}|[1-9]{1}[0-9]{0,12}(\.[0-9]{2})?)$",
                    },
                )
                v_desc_cond: str | None = field(
                    default=None,
                    metadata={
                        "name": "vDescCond",
                        "type": "Element",
                        "namespace": "http://www.portalfiscal.inf.br/nfe",
                        "white_space": "preserve",
                        "pattern": r"^(?:0\.[0-9]{1}[1-9]{1}|0\.[1-9]{1}[0-9]{1}|[1-9]{1}[0-9]{0,12}(\.[0-9]{2})?)$",
                    },
                )
                v_issret: str | None = field(
                    default=None,
                    metadata={
                        "name": "vISSRet",
                        "type": "Element",
                        "namespace": "http://www.portalfiscal.inf.br/nfe",
                        "white_space": "preserve",
                        "pattern": r"^(?:0\.[0-9]{1}[1-9]{1}|0\.[1-9]{1}[0-9]{1}|[1-9]{1}[0-9]{0,12}(\.[0-9]{2})?)$",
                    },
                )
                c_reg_trib: ISSQNtotcRegTrib | None = field(
                    default=None,
                    metadata={
                        "name": "cRegTrib",
                        "type": "Element",
                        "namespace": "http://www.portalfiscal.inf.br/nfe",
                        "white_space": "preserve",
                    },
                )

            @dataclass(kw_only=True)
            class RetTrib:
                """
                :ivar v_ret_pis: Valor Retido de PIS
                :ivar v_ret_cofins: Valor Retido de COFINS
                :ivar v_ret_csll: Valor Retido de CSLL
                :ivar v_bcirrf: Base de Cálculo do IRRF
                :ivar v_irrf: Valor Retido de IRRF
                :ivar v_bcret_prev: Base de Cálculo da Retenção da
                    Previdêncica Social
                :ivar v_ret_prev: Valor da Retenção da Previdêncica
                    Social
                """

                v_ret_pis: str | None = field(
                    default=None,
                    metadata={
                        "name": "vRetPIS",
                        "type": "Element",
                        "namespace": "http://www.portalfiscal.inf.br/nfe",
                        "white_space": "preserve",
                        "pattern": r"^(?:0\.[0-9]{1}[1-9]{1}|0\.[1-9]{1}[0-9]{1}|[1-9]{1}[0-9]{0,12}(\.[0-9]{2})?)$",
                    },
                )
                v_ret_cofins: str | None = field(
                    default=None,
                    metadata={
                        "name": "vRetCOFINS",
                        "type": "Element",
                        "namespace": "http://www.portalfiscal.inf.br/nfe",
                        "white_space": "preserve",
                        "pattern": r"^(?:0\.[0-9]{1}[1-9]{1}|0\.[1-9]{1}[0-9]{1}|[1-9]{1}[0-9]{0,12}(\.[0-9]{2})?)$",
                    },
                )
                v_ret_csll: str | None = field(
                    default=None,
                    metadata={
                        "name": "vRetCSLL",
                        "type": "Element",
                        "namespace": "http://www.portalfiscal.inf.br/nfe",
                        "white_space": "preserve",
                        "pattern": r"^(?:0\.[0-9]{1}[1-9]{1}|0\.[1-9]{1}[0-9]{1}|[1-9]{1}[0-9]{0,12}(\.[0-9]{2})?)$",
                    },
                )
                v_bcirrf: str | None = field(
                    default=None,
                    metadata={
                        "name": "vBCIRRF",
                        "type": "Element",
                        "namespace": "http://www.portalfiscal.inf.br/nfe",
                        "white_space": "preserve",
                        "pattern": r"^(?:0\.[0-9]{1}[1-9]{1}|0\.[1-9]{1}[0-9]{1}|[1-9]{1}[0-9]{0,12}(\.[0-9]{2})?)$",
                    },
                )
                v_irrf: str | None = field(
                    default=None,
                    metadata={
                        "name": "vIRRF",
                        "type": "Element",
                        "namespace": "http://www.portalfiscal.inf.br/nfe",
                        "white_space": "preserve",
                        "pattern": r"^(?:0\.[0-9]{1}[1-9]{1}|0\.[1-9]{1}[0-9]{1}|[1-9]{1}[0-9]{0,12}(\.[0-9]{2})?)$",
                    },
                )
                v_bcret_prev: str | None = field(
                    default=None,
                    metadata={
                        "name": "vBCRetPrev",
                        "type": "Element",
                        "namespace": "http://www.portalfiscal.inf.br/nfe",
                        "white_space": "preserve",
                        "pattern": r"^(?:0\.[0-9]{1}[1-9]{1}|0\.[1-9]{1}[0-9]{1}|[1-9]{1}[0-9]{0,12}(\.[0-9]{2})?)$",
                    },
                )
                v_ret_prev: str | None = field(
                    default=None,
                    metadata={
                        "name": "vRetPrev",
                        "type": "Element",
                        "namespace": "http://www.portalfiscal.inf.br/nfe",
                        "white_space": "preserve",
                        "pattern": r"^(?:0\.[0-9]{1}[1-9]{1}|0\.[1-9]{1}[0-9]{1}|[1-9]{1}[0-9]{0,12}(\.[0-9]{2})?)$",
                    },
                )

        @dataclass(kw_only=True)
        class Transp:
            """
            :ivar mod_frete: Modalidade do frete 0- Contratação do Frete
                por conta do Remetente (CIF); 1- Contratação do Frete
                por conta do destinatário/remetente (FOB); 2-
                Contratação do Frete por conta de terceiros; 3-
                Transporte próprio por conta do remetente; 4- Transporte
                próprio por conta do destinatário; 9- Sem Ocorrência de
                transporte.
            :ivar transporta: Dados do transportador
            :ivar ret_transp: Dados da retenção  ICMS do Transporte
            :ivar veic_transp: Dados do veículo
            :ivar reboque: Dados do reboque/Dolly (v2.0)
            :ivar vagao: Identificação do vagão (v2.0)
            :ivar balsa: Identificação da balsa (v2.0)
            :ivar vol: Dados dos volumes
            """

            mod_frete: TranspmodFrete = field(
                metadata={
                    "name": "modFrete",
                    "type": "Element",
                    "namespace": "http://www.portalfiscal.inf.br/nfe",
                    "white_space": "preserve",
                }
            )
            transporta: TNFe.InfNFe.Transp.Transporta | None = field(
                default=None,
                metadata={
                    "type": "Element",
                    "namespace": "http://www.portalfiscal.inf.br/nfe",
                },
            )
            ret_transp: TNFe.InfNFe.Transp.RetTransp | None = field(
                default=None,
                metadata={
                    "name": "retTransp",
                    "type": "Element",
                    "namespace": "http://www.portalfiscal.inf.br/nfe",
                },
            )
            veic_transp: TVeiculo | None = field(
                default=None,
                metadata={
                    "name": "veicTransp",
                    "type": "Element",
                    "namespace": "http://www.portalfiscal.inf.br/nfe",
                },
            )
            reboque: list[TVeiculo] = field(
                default_factory=list,
                metadata={
                    "type": "Element",
                    "namespace": "http://www.portalfiscal.inf.br/nfe",
                    "max_occurs": 5,
                },
            )
            vagao: str | None = field(
                default=None,
                metadata={
                    "type": "Element",
                    "namespace": "http://www.portalfiscal.inf.br/nfe",
                    "min_length": 1,
                    "max_length": 20,
                    "white_space": "preserve",
                    "pattern": r"^(?:[!-ÿ]{1}[ -ÿ]{0,}[!-ÿ]{1}|[!-ÿ]{1})$",
                },
            )
            balsa: str | None = field(
                default=None,
                metadata={
                    "type": "Element",
                    "namespace": "http://www.portalfiscal.inf.br/nfe",
                    "min_length": 1,
                    "max_length": 20,
                    "white_space": "preserve",
                    "pattern": r"^(?:[!-ÿ]{1}[ -ÿ]{0,}[!-ÿ]{1}|[!-ÿ]{1})$",
                },
            )
            vol: list[TNFe.InfNFe.Transp.Vol] = field(
                default_factory=list,
                metadata={
                    "type": "Element",
                    "namespace": "http://www.portalfiscal.inf.br/nfe",
                    "max_occurs": 5000,
                },
            )

            @dataclass(kw_only=True)
            class Transporta:
                """
                :ivar cnpj: CNPJ do transportador
                :ivar cpf: CPF do transportador
                :ivar x_nome: Razão Social ou nome do transportador
                :ivar ie: Inscrição Estadual (v2.0)
                :ivar x_ender: Endereço completo
                :ivar x_mun: Nome do munícipio
                :ivar uf: Sigla da UF
                """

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
                x_nome: str | None = field(
                    default=None,
                    metadata={
                        "name": "xNome",
                        "type": "Element",
                        "namespace": "http://www.portalfiscal.inf.br/nfe",
                        "min_length": 2,
                        "max_length": 60,
                        "white_space": "preserve",
                        "pattern": r"^(?:[!-ÿ]{1}[ -ÿ]{0,}[!-ÿ]{1}|[!-ÿ]{1})$",
                    },
                )
                ie: str | None = field(
                    default=None,
                    metadata={
                        "name": "IE",
                        "type": "Element",
                        "namespace": "http://www.portalfiscal.inf.br/nfe",
                        "max_length": 14,
                        "white_space": "preserve",
                        "pattern": r"^(?:ISENTO|[0-9]{2,14})$",
                    },
                )
                x_ender: str | None = field(
                    default=None,
                    metadata={
                        "name": "xEnder",
                        "type": "Element",
                        "namespace": "http://www.portalfiscal.inf.br/nfe",
                        "min_length": 1,
                        "max_length": 60,
                        "white_space": "preserve",
                        "pattern": r"^(?:[!-ÿ]{1}[ -ÿ]{0,}[!-ÿ]{1}|[!-ÿ]{1})$",
                    },
                )
                x_mun: str | None = field(
                    default=None,
                    metadata={
                        "name": "xMun",
                        "type": "Element",
                        "namespace": "http://www.portalfiscal.inf.br/nfe",
                        "min_length": 1,
                        "max_length": 60,
                        "white_space": "preserve",
                        "pattern": r"^(?:[!-ÿ]{1}[ -ÿ]{0,}[!-ÿ]{1}|[!-ÿ]{1})$",
                    },
                )
                uf: TUf | None = field(
                    default=None,
                    metadata={
                        "name": "UF",
                        "type": "Element",
                        "namespace": "http://www.portalfiscal.inf.br/nfe",
                    },
                )

            @dataclass(kw_only=True)
            class RetTransp:
                """
                :ivar v_serv: Valor do Serviço
                :ivar v_bcret: BC da Retenção do ICMS
                :ivar p_icmsret: Alíquota da Retenção
                :ivar v_icmsret: Valor do ICMS Retido
                :ivar cfop: Código Fiscal de Operações e Prestações
                :ivar c_mun_fg: Código do Município de Ocorrência do
                    Fato Gerador (utilizar a tabela do IBGE)
                """

                v_serv: str = field(
                    metadata={
                        "name": "vServ",
                        "type": "Element",
                        "namespace": "http://www.portalfiscal.inf.br/nfe",
                        "white_space": "preserve",
                        "pattern": r"^(?:0|0\.[0-9]{2}|[1-9]{1}[0-9]{0,12}(\.[0-9]{2})?)$",
                    }
                )
                v_bcret: str = field(
                    metadata={
                        "name": "vBCRet",
                        "type": "Element",
                        "namespace": "http://www.portalfiscal.inf.br/nfe",
                        "white_space": "preserve",
                        "pattern": r"^(?:0|0\.[0-9]{2}|[1-9]{1}[0-9]{0,12}(\.[0-9]{2})?)$",
                    }
                )
                p_icmsret: str = field(
                    metadata={
                        "name": "pICMSRet",
                        "type": "Element",
                        "namespace": "http://www.portalfiscal.inf.br/nfe",
                        "white_space": "preserve",
                        "pattern": r"^(?:0|0\.[0-9]{2,4}|[1-9]{1}[0-9]{0,2}(\.[0-9]{2,4})?)$",
                    }
                )
                v_icmsret: str = field(
                    metadata={
                        "name": "vICMSRet",
                        "type": "Element",
                        "namespace": "http://www.portalfiscal.inf.br/nfe",
                        "white_space": "preserve",
                        "pattern": r"^(?:0|0\.[0-9]{2}|[1-9]{1}[0-9]{0,12}(\.[0-9]{2})?)$",
                    }
                )
                cfop: str = field(
                    metadata={
                        "name": "CFOP",
                        "type": "Element",
                        "namespace": "http://www.portalfiscal.inf.br/nfe",
                        "white_space": "preserve",
                        "pattern": r"^(?:[1,2,3,5,6,7]{1}[0-9]{3})$",
                    }
                )
                c_mun_fg: str = field(
                    metadata={
                        "name": "cMunFG",
                        "type": "Element",
                        "namespace": "http://www.portalfiscal.inf.br/nfe",
                        "white_space": "preserve",
                        "pattern": r"^(?:[0-9]{7})$",
                    }
                )

            @dataclass(kw_only=True)
            class Vol:
                """
                :ivar q_vol: Quantidade de volumes transportados
                :ivar esp: Espécie dos volumes transportados
                :ivar marca: Marca dos volumes transportados
                :ivar n_vol: Numeração dos volumes transportados
                :ivar peso_l: Peso líquido (em kg)
                :ivar peso_b: Peso bruto (em kg)
                :ivar lacres:
                """

                q_vol: str | None = field(
                    default=None,
                    metadata={
                        "name": "qVol",
                        "type": "Element",
                        "namespace": "http://www.portalfiscal.inf.br/nfe",
                        "white_space": "preserve",
                        "pattern": r"^(?:[0-9]{1,15})$",
                    },
                )
                esp: str | None = field(
                    default=None,
                    metadata={
                        "type": "Element",
                        "namespace": "http://www.portalfiscal.inf.br/nfe",
                        "min_length": 1,
                        "max_length": 60,
                        "white_space": "preserve",
                        "pattern": r"^(?:[!-ÿ]{1}[ -ÿ]{0,}[!-ÿ]{1}|[!-ÿ]{1})$",
                    },
                )
                marca: str | None = field(
                    default=None,
                    metadata={
                        "type": "Element",
                        "namespace": "http://www.portalfiscal.inf.br/nfe",
                        "min_length": 1,
                        "max_length": 60,
                        "white_space": "preserve",
                        "pattern": r"^(?:[!-ÿ]{1}[ -ÿ]{0,}[!-ÿ]{1}|[!-ÿ]{1})$",
                    },
                )
                n_vol: str | None = field(
                    default=None,
                    metadata={
                        "name": "nVol",
                        "type": "Element",
                        "namespace": "http://www.portalfiscal.inf.br/nfe",
                        "min_length": 1,
                        "max_length": 60,
                        "white_space": "preserve",
                        "pattern": r"^(?:[!-ÿ]{1}[ -ÿ]{0,}[!-ÿ]{1}|[!-ÿ]{1})$",
                    },
                )
                peso_l: str | None = field(
                    default=None,
                    metadata={
                        "name": "pesoL",
                        "type": "Element",
                        "namespace": "http://www.portalfiscal.inf.br/nfe",
                        "white_space": "preserve",
                        "pattern": r"^(?:0|0\.[0-9]{3}|[1-9]{1}[0-9]{0,11}(\.[0-9]{3})?)$",
                    },
                )
                peso_b: str | None = field(
                    default=None,
                    metadata={
                        "name": "pesoB",
                        "type": "Element",
                        "namespace": "http://www.portalfiscal.inf.br/nfe",
                        "white_space": "preserve",
                        "pattern": r"^(?:0|0\.[0-9]{3}|[1-9]{1}[0-9]{0,11}(\.[0-9]{3})?)$",
                    },
                )
                lacres: list[TNFe.InfNFe.Transp.Vol.Lacres] = field(
                    default_factory=list,
                    metadata={
                        "type": "Element",
                        "namespace": "http://www.portalfiscal.inf.br/nfe",
                        "max_occurs": 5000,
                    },
                )

                @dataclass(kw_only=True)
                class Lacres:
                    """
                    :ivar n_lacre: Número dos Lacres
                    """

                    n_lacre: str = field(
                        metadata={
                            "name": "nLacre",
                            "type": "Element",
                            "namespace": "http://www.portalfiscal.inf.br/nfe",
                            "min_length": 1,
                            "max_length": 60,
                            "white_space": "preserve",
                            "pattern": r"^(?:[!-ÿ]{1}[ -ÿ]{0,}[!-ÿ]{1}|[!-ÿ]{1})$",
                        }
                    )

        @dataclass(kw_only=True)
        class Cobr:
            """
            :ivar fat: Dados da fatura
            :ivar dup: Dados das duplicatas NT 2011/004
            """

            fat: TNFe.InfNFe.Cobr.Fat | None = field(
                default=None,
                metadata={
                    "type": "Element",
                    "namespace": "http://www.portalfiscal.inf.br/nfe",
                },
            )
            dup: list[TNFe.InfNFe.Cobr.Dup] = field(
                default_factory=list,
                metadata={
                    "type": "Element",
                    "namespace": "http://www.portalfiscal.inf.br/nfe",
                    "max_occurs": 120,
                },
            )

            @dataclass(kw_only=True)
            class Fat:
                """
                :ivar n_fat: Número da fatura
                :ivar v_orig: Valor original da fatura
                :ivar v_desc: Valor do desconto da fatura
                :ivar v_liq: Valor líquido da fatura
                """

                n_fat: str | None = field(
                    default=None,
                    metadata={
                        "name": "nFat",
                        "type": "Element",
                        "namespace": "http://www.portalfiscal.inf.br/nfe",
                        "min_length": 1,
                        "max_length": 60,
                        "white_space": "preserve",
                        "pattern": r"^(?:[!-ÿ]{1}[ -ÿ]{0,}[!-ÿ]{1}|[!-ÿ]{1})$",
                    },
                )
                v_orig: str | None = field(
                    default=None,
                    metadata={
                        "name": "vOrig",
                        "type": "Element",
                        "namespace": "http://www.portalfiscal.inf.br/nfe",
                        "white_space": "preserve",
                        "pattern": r"^(?:0|0\.[0-9]{2}|[1-9]{1}[0-9]{0,12}(\.[0-9]{2})?)$",
                    },
                )
                v_desc: str | None = field(
                    default=None,
                    metadata={
                        "name": "vDesc",
                        "type": "Element",
                        "namespace": "http://www.portalfiscal.inf.br/nfe",
                        "white_space": "preserve",
                        "pattern": r"^(?:0|0\.[0-9]{2}|[1-9]{1}[0-9]{0,12}(\.[0-9]{2})?)$",
                    },
                )
                v_liq: str | None = field(
                    default=None,
                    metadata={
                        "name": "vLiq",
                        "type": "Element",
                        "namespace": "http://www.portalfiscal.inf.br/nfe",
                        "white_space": "preserve",
                        "pattern": r"^(?:0|0\.[0-9]{2}|[1-9]{1}[0-9]{0,12}(\.[0-9]{2})?)$",
                    },
                )

            @dataclass(kw_only=True)
            class Dup:
                """
                :ivar n_dup: Número da duplicata
                :ivar d_venc: Data de vencimento da duplicata (AAAA-MM-
                    DD)
                :ivar v_dup: Valor da duplicata
                """

                n_dup: str | None = field(
                    default=None,
                    metadata={
                        "name": "nDup",
                        "type": "Element",
                        "namespace": "http://www.portalfiscal.inf.br/nfe",
                        "min_length": 1,
                        "max_length": 60,
                        "white_space": "preserve",
                        "pattern": r"^(?:[!-ÿ]{1}[ -ÿ]{0,}[!-ÿ]{1}|[!-ÿ]{1})$",
                    },
                )
                d_venc: str | None = field(
                    default=None,
                    metadata={
                        "name": "dVenc",
                        "type": "Element",
                        "namespace": "http://www.portalfiscal.inf.br/nfe",
                        "white_space": "preserve",
                        "pattern": r"^(?:(((20(([02468][048])|([13579][26]))-02-29))|(20[0-9][0-9])-((((0[1-9])|(1[0-2]))-((0[1-9])|(1\d)|(2[0-8])))|((((0[13578])|(1[02]))-31)|(((0[1,3-9])|(1[0-2]))-(29|30))))))$",
                    },
                )
                v_dup: str = field(
                    metadata={
                        "name": "vDup",
                        "type": "Element",
                        "namespace": "http://www.portalfiscal.inf.br/nfe",
                        "white_space": "preserve",
                        "pattern": r"^(?:0\.[0-9]{1}[1-9]{1}|0\.[1-9]{1}[0-9]{1}|[1-9]{1}[0-9]{0,12}(\.[0-9]{2})?)$",
                    }
                )

        @dataclass(kw_only=True)
        class Pag:
            """
            :ivar det_pag: Grupo de detalhamento da forma de pagamento.
            :ivar v_troco: Valor do Troco.
            """

            det_pag: list[TNFe.InfNFe.Pag.DetPag] = field(
                default_factory=list,
                metadata={
                    "name": "detPag",
                    "type": "Element",
                    "namespace": "http://www.portalfiscal.inf.br/nfe",
                    "min_occurs": 1,
                    "max_occurs": 100,
                },
            )
            v_troco: str | None = field(
                default=None,
                metadata={
                    "name": "vTroco",
                    "type": "Element",
                    "namespace": "http://www.portalfiscal.inf.br/nfe",
                    "white_space": "preserve",
                    "pattern": r"^(?:0|0\.[0-9]{2}|[1-9]{1}[0-9]{0,12}(\.[0-9]{2})?)$",
                },
            )

            @dataclass(kw_only=True)
            class DetPag:
                """
                :ivar ind_pag: Indicador da Forma de
                    Pagamento:0-Pagamento à Vista;1-Pagamento à Prazo;
                :ivar t_pag: Forma de Pagamento:
                :ivar x_pag: Descrição do Meio de Pagamento
                :ivar v_pag: Valor do Pagamento. Esta tag poderá ser
                    omitida quando a tag tPag=90 (Sem Pagamento), caso
                    contrário deverá ser preenchida.
                :ivar d_pag: Data do Pagamento
                :ivar cnpjpag: CNPJ transacional do pagamento -
                    Preencher informando o CNPJ do estabelecimento onde
                    o pagamento foi processado/transacionado/recebido
                    quando a emissão do documento fiscal ocorrer em
                    estabelecimento distinto
                :ivar ufpag: UF do CNPJ do estabelecimento onde o
                    pagamento foi processado/transacionado/recebido.
                :ivar card: Grupo de Cartões, PIX, Boletos e outros
                    Pagamentos Eletrônicos
                """

                ind_pag: DetPagindPag | None = field(
                    default=None,
                    metadata={
                        "name": "indPag",
                        "type": "Element",
                        "namespace": "http://www.portalfiscal.inf.br/nfe",
                        "white_space": "preserve",
                    },
                )
                t_pag: str = field(
                    metadata={
                        "name": "tPag",
                        "type": "Element",
                        "namespace": "http://www.portalfiscal.inf.br/nfe",
                        "white_space": "preserve",
                        "pattern": r"^(?:[0-9]{2})$",
                    }
                )
                x_pag: str | None = field(
                    default=None,
                    metadata={
                        "name": "xPag",
                        "type": "Element",
                        "namespace": "http://www.portalfiscal.inf.br/nfe",
                        "min_length": 2,
                        "max_length": 60,
                        "white_space": "preserve",
                        "pattern": r"^(?:[!-ÿ]{1}[ -ÿ]{0,}[!-ÿ]{1}|[!-ÿ]{1})$",
                    },
                )
                v_pag: str = field(
                    metadata={
                        "name": "vPag",
                        "type": "Element",
                        "namespace": "http://www.portalfiscal.inf.br/nfe",
                        "white_space": "preserve",
                        "pattern": r"^(?:0|0\.[0-9]{2}|[1-9]{1}[0-9]{0,12}(\.[0-9]{2})?)$",
                    }
                )
                d_pag: str | None = field(
                    default=None,
                    metadata={
                        "name": "dPag",
                        "type": "Element",
                        "namespace": "http://www.portalfiscal.inf.br/nfe",
                        "white_space": "preserve",
                        "pattern": r"^(?:(((20(([02468][048])|([13579][26]))-02-29))|(20[0-9][0-9])-((((0[1-9])|(1[0-2]))-((0[1-9])|(1\d)|(2[0-8])))|((((0[13578])|(1[02]))-31)|(((0[1,3-9])|(1[0-2]))-(29|30))))))$",
                    },
                )
                cnpjpag: str | None = field(
                    default=None,
                    metadata={
                        "name": "CNPJPag",
                        "type": "Element",
                        "namespace": "http://www.portalfiscal.inf.br/nfe",
                        "max_length": 14,
                        "white_space": "preserve",
                        "pattern": r"^(?:[0-9A-Z]{12}[0-9]{2})$",
                    },
                )
                ufpag: TUfEmi | None = field(
                    default=None,
                    metadata={
                        "name": "UFPag",
                        "type": "Element",
                        "namespace": "http://www.portalfiscal.inf.br/nfe",
                    },
                )
                card: TNFe.InfNFe.Pag.DetPag.Card | None = field(
                    default=None,
                    metadata={
                        "type": "Element",
                        "namespace": "http://www.portalfiscal.inf.br/nfe",
                    },
                )

                @dataclass(kw_only=True)
                class Card:
                    """
                    :ivar tp_integra: Tipo de Integração do processo de
                        pagamento com o sistema de automação da empresa:
                        1 - Pagamento integrado com o sistema de
                        automação da empresa (Ex.: equipamento TEF,
                        Comércio Eletrônico, POS Integrado); 2 -
                        Pagamento não integrado com o sistema de
                        automação da empresa (Ex.: equipamento POS
                        Simples).
                    :ivar cnpj: CNPJ da instituição de pagamento
                    :ivar t_band: Bandeira da operadora de cartão
                    :ivar c_aut: Número de autorização da operação com
                        cartões, PIX, boletos e outros pagamentos
                        eletrônicos
                    :ivar cnpjreceb: CNPJ do beneficiário do pagamento
                    :ivar id_term_pag: Identificador do terminal de
                        pagamento
                    """

                    tp_integra: CardtpIntegra = field(
                        metadata={
                            "name": "tpIntegra",
                            "type": "Element",
                            "namespace": "http://www.portalfiscal.inf.br/nfe",
                            "white_space": "preserve",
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
                            "pattern": r"^(?:[0-9A-Z]{12}[0-9]{2})$",
                        },
                    )
                    t_band: str | None = field(
                        default=None,
                        metadata={
                            "name": "tBand",
                            "type": "Element",
                            "namespace": "http://www.portalfiscal.inf.br/nfe",
                            "white_space": "preserve",
                            "pattern": r"^(?:[0-9]{2})$",
                        },
                    )
                    c_aut: str | None = field(
                        default=None,
                        metadata={
                            "name": "cAut",
                            "type": "Element",
                            "namespace": "http://www.portalfiscal.inf.br/nfe",
                            "min_length": 1,
                            "max_length": 128,
                            "white_space": "preserve",
                            "pattern": r"^(?:[!-ÿ]{1}[ -ÿ]{0,}[!-ÿ]{1}|[!-ÿ]{1})$",
                        },
                    )
                    cnpjreceb: str | None = field(
                        default=None,
                        metadata={
                            "name": "CNPJReceb",
                            "type": "Element",
                            "namespace": "http://www.portalfiscal.inf.br/nfe",
                            "max_length": 14,
                            "white_space": "preserve",
                            "pattern": r"^(?:[0-9A-Z]{12}[0-9]{2})$",
                        },
                    )
                    id_term_pag: str | None = field(
                        default=None,
                        metadata={
                            "name": "idTermPag",
                            "type": "Element",
                            "namespace": "http://www.portalfiscal.inf.br/nfe",
                            "min_length": 1,
                            "max_length": 40,
                            "white_space": "preserve",
                            "pattern": r"^(?:[!-ÿ]{1}[ -ÿ]{0,}[!-ÿ]{1}|[!-ÿ]{1})$",
                        },
                    )

        @dataclass(kw_only=True)
        class InfIntermed:
            """
            :ivar cnpj: CNPJ do Intermediador da Transação (agenciador,
                plataforma de delivery, marketplace e similar) de
                serviços e de negócios.
            :ivar id_cad_int_tran: Identificador cadastrado no
                intermediador
            """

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
            id_cad_int_tran: str = field(
                metadata={
                    "name": "idCadIntTran",
                    "type": "Element",
                    "namespace": "http://www.portalfiscal.inf.br/nfe",
                    "min_length": 2,
                    "max_length": 60,
                    "white_space": "preserve",
                    "pattern": r"^(?:[!-ÿ]{1}[ -ÿ]{0,}[!-ÿ]{1}|[!-ÿ]{1})$",
                }
            )

        @dataclass(kw_only=True)
        class InfAdic:
            """
            :ivar inf_ad_fisco: Informações adicionais de interesse do
                Fisco (v2.0)
            :ivar inf_cpl: Informações complementares de interesse do
                Contribuinte
            :ivar obs_cont: Campo de uso livre do contribuinte informar
                o nome do campo no atributo xCampo e o conteúdo do campo
                no xTexto
            :ivar obs_fisco: Campo de uso exclusivo do Fisco informar o
                nome do campo no atributo xCampo e o conteúdo do campo
                no xTexto
            :ivar proc_ref: Grupo de informações do  processo
                referenciado
            """

            inf_ad_fisco: str | None = field(
                default=None,
                metadata={
                    "name": "infAdFisco",
                    "type": "Element",
                    "namespace": "http://www.portalfiscal.inf.br/nfe",
                    "min_length": 1,
                    "max_length": 2000,
                    "white_space": "preserve",
                    "pattern": r"^(?:[!-ÿ]{1}[ -ÿ]{0,}[!-ÿ]{1}|[!-ÿ]{1})$",
                },
            )
            inf_cpl: str | None = field(
                default=None,
                metadata={
                    "name": "infCpl",
                    "type": "Element",
                    "namespace": "http://www.portalfiscal.inf.br/nfe",
                    "min_length": 1,
                    "max_length": 5000,
                    "white_space": "preserve",
                    "pattern": r"^(?:[!-ÿ]{1}[ -ÿ]{0,}[!-ÿ]{1}|[!-ÿ]{1})$",
                },
            )
            obs_cont: list[TNFe.InfNFe.InfAdic.ObsCont] = field(
                default_factory=list,
                metadata={
                    "name": "obsCont",
                    "type": "Element",
                    "namespace": "http://www.portalfiscal.inf.br/nfe",
                    "max_occurs": 10,
                },
            )
            obs_fisco: list[TNFe.InfNFe.InfAdic.ObsFisco] = field(
                default_factory=list,
                metadata={
                    "name": "obsFisco",
                    "type": "Element",
                    "namespace": "http://www.portalfiscal.inf.br/nfe",
                    "max_occurs": 10,
                },
            )
            proc_ref: list[TNFe.InfNFe.InfAdic.ProcRef] = field(
                default_factory=list,
                metadata={
                    "name": "procRef",
                    "type": "Element",
                    "namespace": "http://www.portalfiscal.inf.br/nfe",
                    "max_occurs": 100,
                },
            )

            @dataclass(kw_only=True)
            class ObsCont:
                x_texto: str = field(
                    metadata={
                        "name": "xTexto",
                        "type": "Element",
                        "namespace": "http://www.portalfiscal.inf.br/nfe",
                        "min_length": 1,
                        "max_length": 60,
                        "white_space": "preserve",
                        "pattern": r"^(?:[!-ÿ]{1}[ -ÿ]{0,}[!-ÿ]{1}|[!-ÿ]{1})$",
                    }
                )
                x_campo: str = field(
                    metadata={
                        "name": "xCampo",
                        "type": "Attribute",
                        "min_length": 1,
                        "max_length": 20,
                        "white_space": "preserve",
                        "pattern": r"^(?:[!-ÿ]{1}[ -ÿ]{0,}[!-ÿ]{1}|[!-ÿ]{1})$",
                    }
                )

            @dataclass(kw_only=True)
            class ObsFisco:
                x_texto: str = field(
                    metadata={
                        "name": "xTexto",
                        "type": "Element",
                        "namespace": "http://www.portalfiscal.inf.br/nfe",
                        "min_length": 1,
                        "max_length": 60,
                        "white_space": "preserve",
                        "pattern": r"^(?:[!-ÿ]{1}[ -ÿ]{0,}[!-ÿ]{1}|[!-ÿ]{1})$",
                    }
                )
                x_campo: str = field(
                    metadata={
                        "name": "xCampo",
                        "type": "Attribute",
                        "min_length": 1,
                        "max_length": 20,
                        "white_space": "preserve",
                        "pattern": r"^(?:[!-ÿ]{1}[ -ÿ]{0,}[!-ÿ]{1}|[!-ÿ]{1})$",
                    }
                )

            @dataclass(kw_only=True)
            class ProcRef:
                """
                :ivar n_proc: Indentificador do processo ou ato
                    concessório
                :ivar ind_proc: Origem do processo, informar com: 0 -
                    SEFAZ; 1 - Justiça Federal; 2 - Justiça Estadual; 3
                    - Secex/RFB; 4 - CONFAZ; 9 - Outros.
                :ivar tp_ato: Tipo do ato concessório Para origem do
                    Processo na SEFAZ (indProc=0), informar o tipo de
                    ato concessório: 08 - Termo de Acordo; 10 - Regime
                    Especial; 12 - Autorização específica; 14 - Ajuste
                    SINIEF; 15 - Convênio ICMS.
                """

                n_proc: str = field(
                    metadata={
                        "name": "nProc",
                        "type": "Element",
                        "namespace": "http://www.portalfiscal.inf.br/nfe",
                        "min_length": 1,
                        "max_length": 60,
                        "white_space": "preserve",
                        "pattern": r"^(?:[!-ÿ]{1}[ -ÿ]{0,}[!-ÿ]{1}|[!-ÿ]{1})$",
                    }
                )
                ind_proc: ProcRefindProc = field(
                    metadata={
                        "name": "indProc",
                        "type": "Element",
                        "namespace": "http://www.portalfiscal.inf.br/nfe",
                        "white_space": "preserve",
                    }
                )
                tp_ato: ProcReftpAto | None = field(
                    default=None,
                    metadata={
                        "name": "tpAto",
                        "type": "Element",
                        "namespace": "http://www.portalfiscal.inf.br/nfe",
                        "white_space": "preserve",
                    },
                )

        @dataclass(kw_only=True)
        class Exporta:
            """
            :ivar ufsaida_pais: Sigla da UF de Embarque ou de
                transposição de fronteira
            :ivar x_loc_exporta: Local de Embarque ou de transposição de
                fronteira
            :ivar x_loc_despacho: Descrição do local de despacho
            """

            ufsaida_pais: TUfEmi = field(
                metadata={
                    "name": "UFSaidaPais",
                    "type": "Element",
                    "namespace": "http://www.portalfiscal.inf.br/nfe",
                }
            )
            x_loc_exporta: str = field(
                metadata={
                    "name": "xLocExporta",
                    "type": "Element",
                    "namespace": "http://www.portalfiscal.inf.br/nfe",
                    "min_length": 1,
                    "max_length": 60,
                    "white_space": "preserve",
                    "pattern": r"^(?:[!-ÿ]{1}[ -ÿ]{0,}[!-ÿ]{1}|[!-ÿ]{1})$",
                }
            )
            x_loc_despacho: str | None = field(
                default=None,
                metadata={
                    "name": "xLocDespacho",
                    "type": "Element",
                    "namespace": "http://www.portalfiscal.inf.br/nfe",
                    "min_length": 1,
                    "max_length": 60,
                    "white_space": "preserve",
                    "pattern": r"^(?:[!-ÿ]{1}[ -ÿ]{0,}[!-ÿ]{1}|[!-ÿ]{1})$",
                },
            )

        @dataclass(kw_only=True)
        class Compra:
            """
            :ivar x_nemp: Informação da Nota de Empenho de compras
                públicas (NT2011/004)
            :ivar x_ped: Informação do pedido
            :ivar x_cont: Informação do contrato
            """

            x_nemp: str | None = field(
                default=None,
                metadata={
                    "name": "xNEmp",
                    "type": "Element",
                    "namespace": "http://www.portalfiscal.inf.br/nfe",
                    "min_length": 1,
                    "max_length": 22,
                    "white_space": "preserve",
                    "pattern": r"^(?:[!-ÿ]{1}[ -ÿ]{0,}[!-ÿ]{1}|[!-ÿ]{1})$",
                },
            )
            x_ped: str | None = field(
                default=None,
                metadata={
                    "name": "xPed",
                    "type": "Element",
                    "namespace": "http://www.portalfiscal.inf.br/nfe",
                    "min_length": 1,
                    "max_length": 60,
                    "white_space": "preserve",
                    "pattern": r"^(?:[!-ÿ]{1}[ -ÿ]{0,}[!-ÿ]{1}|[!-ÿ]{1})$",
                },
            )
            x_cont: str | None = field(
                default=None,
                metadata={
                    "name": "xCont",
                    "type": "Element",
                    "namespace": "http://www.portalfiscal.inf.br/nfe",
                    "min_length": 1,
                    "max_length": 60,
                    "white_space": "preserve",
                    "pattern": r"^(?:[!-ÿ]{1}[ -ÿ]{0,}[!-ÿ]{1}|[!-ÿ]{1})$",
                },
            )

        @dataclass(kw_only=True)
        class Cana:
            """
            :ivar safra: Identificação da safra
            :ivar ref: Mês e Ano de Referência, formato: MM/AAAA
            :ivar for_dia: Fornecimentos diários
            :ivar q_tot_mes: Total do mês
            :ivar q_tot_ant: Total Anterior
            :ivar q_tot_ger: Total Geral
            :ivar deduc: Deduções - Taxas e Contribuições
            :ivar v_for: Valor  dos fornecimentos
            :ivar v_tot_ded: Valor Total das Deduções
            :ivar v_liq_for: Valor Líquido dos fornecimentos
            """

            safra: str = field(
                metadata={
                    "type": "Element",
                    "namespace": "http://www.portalfiscal.inf.br/nfe",
                    "min_length": 4,
                    "max_length": 9,
                    "white_space": "preserve",
                    "pattern": r"^(?:[!-ÿ]{1}[ -ÿ]{0,}[!-ÿ]{1}|[!-ÿ]{1})$",
                }
            )
            ref: str = field(
                metadata={
                    "type": "Element",
                    "namespace": "http://www.portalfiscal.inf.br/nfe",
                    "white_space": "preserve",
                    "pattern": r"^(?:(0[1-9]|1[0-2])([/][2][0-9][0-9][0-9]))$",
                }
            )
            for_dia: list[TNFe.InfNFe.Cana.ForDia] = field(
                default_factory=list,
                metadata={
                    "name": "forDia",
                    "type": "Element",
                    "namespace": "http://www.portalfiscal.inf.br/nfe",
                    "min_occurs": 1,
                    "max_occurs": 31,
                },
            )
            q_tot_mes: str = field(
                metadata={
                    "name": "qTotMes",
                    "type": "Element",
                    "namespace": "http://www.portalfiscal.inf.br/nfe",
                    "white_space": "preserve",
                    "pattern": r"^(?:0|0\.[0-9]{1,10}|[1-9]{1}[0-9]{0,10}|[1-9]{1}[0-9]{0,10}(\.[0-9]{1,10})?)$",
                }
            )
            q_tot_ant: str = field(
                metadata={
                    "name": "qTotAnt",
                    "type": "Element",
                    "namespace": "http://www.portalfiscal.inf.br/nfe",
                    "white_space": "preserve",
                    "pattern": r"^(?:0|0\.[0-9]{1,10}|[1-9]{1}[0-9]{0,10}|[1-9]{1}[0-9]{0,10}(\.[0-9]{1,10})?)$",
                }
            )
            q_tot_ger: str = field(
                metadata={
                    "name": "qTotGer",
                    "type": "Element",
                    "namespace": "http://www.portalfiscal.inf.br/nfe",
                    "white_space": "preserve",
                    "pattern": r"^(?:0|0\.[0-9]{1,10}|[1-9]{1}[0-9]{0,10}|[1-9]{1}[0-9]{0,10}(\.[0-9]{1,10})?)$",
                }
            )
            deduc: list[TNFe.InfNFe.Cana.Deduc] = field(
                default_factory=list,
                metadata={
                    "type": "Element",
                    "namespace": "http://www.portalfiscal.inf.br/nfe",
                    "max_occurs": 10,
                },
            )
            v_for: str = field(
                metadata={
                    "name": "vFor",
                    "type": "Element",
                    "namespace": "http://www.portalfiscal.inf.br/nfe",
                    "white_space": "preserve",
                    "pattern": r"^(?:0|0\.[0-9]{2}|[1-9]{1}[0-9]{0,12}(\.[0-9]{2})?)$",
                }
            )
            v_tot_ded: str = field(
                metadata={
                    "name": "vTotDed",
                    "type": "Element",
                    "namespace": "http://www.portalfiscal.inf.br/nfe",
                    "white_space": "preserve",
                    "pattern": r"^(?:0|0\.[0-9]{2}|[1-9]{1}[0-9]{0,12}(\.[0-9]{2})?)$",
                }
            )
            v_liq_for: str = field(
                metadata={
                    "name": "vLiqFor",
                    "type": "Element",
                    "namespace": "http://www.portalfiscal.inf.br/nfe",
                    "white_space": "preserve",
                    "pattern": r"^(?:0|0\.[0-9]{2}|[1-9]{1}[0-9]{0,12}(\.[0-9]{2})?)$",
                }
            )

            @dataclass(kw_only=True)
            class ForDia:
                """
                :ivar qtde: Quantidade em quilogramas - peso líquido
                :ivar dia: Número do dia
                """

                qtde: str = field(
                    metadata={
                        "type": "Element",
                        "namespace": "http://www.portalfiscal.inf.br/nfe",
                        "white_space": "preserve",
                        "pattern": r"^(?:0|0\.[0-9]{1,10}|[1-9]{1}[0-9]{0,10}|[1-9]{1}[0-9]{0,10}(\.[0-9]{1,10})?)$",
                    }
                )
                dia: str = field(
                    metadata={
                        "type": "Attribute",
                        "white_space": "preserve",
                        "pattern": r"^(?:[1-9]|[1][0-9]|[2][0-9]|[3][0-1])$",
                    }
                )

            @dataclass(kw_only=True)
            class Deduc:
                """
                :ivar x_ded: Descrição da Dedução
                :ivar v_ded: valor da dedução
                """

                x_ded: str = field(
                    metadata={
                        "name": "xDed",
                        "type": "Element",
                        "namespace": "http://www.portalfiscal.inf.br/nfe",
                        "min_length": 1,
                        "max_length": 60,
                        "white_space": "preserve",
                        "pattern": r"^(?:[!-ÿ]{1}[ -ÿ]{0,}[!-ÿ]{1}|[!-ÿ]{1})$",
                    }
                )
                v_ded: str = field(
                    metadata={
                        "name": "vDed",
                        "type": "Element",
                        "namespace": "http://www.portalfiscal.inf.br/nfe",
                        "white_space": "preserve",
                        "pattern": r"^(?:0|0\.[0-9]{2}|[1-9]{1}[0-9]{0,12}(\.[0-9]{2})?)$",
                    }
                )

        @dataclass(kw_only=True)
        class InfSolicNFF:
            """
            :ivar x_solic: Solicitação do pedido de emissão da NFF
            """

            x_solic: str = field(
                metadata={
                    "name": "xSolic",
                    "type": "Element",
                    "namespace": "http://www.portalfiscal.inf.br/nfe",
                    "min_length": 2,
                    "max_length": 5000,
                    "white_space": "preserve",
                    "pattern": r"^(?:[!-ÿ]{1}[ -ÿ]{0,}[!-ÿ]{1}|[!-ÿ]{1})$",
                }
            )

        @dataclass(kw_only=True)
        class Agropecuario:
            """
            :ivar defensivo: Defensivo Agrícola / Agrotóxico
            :ivar guia_transito: Guias De Trânsito de produtos
                agropecurários animais, vegetais e de origem florestal.
            """

            defensivo: list[TNFe.InfNFe.Agropecuario.Defensivo] = field(
                default_factory=list,
                metadata={
                    "type": "Element",
                    "namespace": "http://www.portalfiscal.inf.br/nfe",
                    "max_occurs": 20,
                },
            )
            guia_transito: TNFe.InfNFe.Agropecuario.GuiaTransito | None = (
                field(
                    default=None,
                    metadata={
                        "name": "guiaTransito",
                        "type": "Element",
                        "namespace": "http://www.portalfiscal.inf.br/nfe",
                    },
                )
            )

            @dataclass(kw_only=True)
            class Defensivo:
                """
                :ivar n_receituario: Número do Receituário ou Receita do
                    Defensivo / Agrotóxico
                :ivar cpfresp_tec: CPF do Responsável Técnico pelo
                    receituário
                """

                n_receituario: str = field(
                    metadata={
                        "name": "nReceituario",
                        "type": "Element",
                        "namespace": "http://www.portalfiscal.inf.br/nfe",
                        "min_length": 1,
                        "max_length": 30,
                        "white_space": "preserve",
                        "pattern": r"^(?:[!-ÿ]{1}[ -ÿ]{0,}[!-ÿ]{1}|[!-ÿ]{1})$",
                    }
                )
                cpfresp_tec: str = field(
                    metadata={
                        "name": "CPFRespTec",
                        "type": "Element",
                        "namespace": "http://www.portalfiscal.inf.br/nfe",
                        "max_length": 11,
                        "white_space": "preserve",
                        "pattern": r"^(?:[0-9]{11})$",
                    }
                )

            @dataclass(kw_only=True)
            class GuiaTransito:
                """
                :ivar tp_guia: Tipo da Guia: 1 - GTA; 2 - TTA; 3 - DTA;
                    4 - ATV; 5 - PTV; 6 - GTV; 7 - Guia Florestal (DOF,
                    SisFlora - PA e MT, SIAM - MG)
                :ivar ufguia:
                :ivar serie_guia: Série da Guia
                :ivar n_guia: Número da Guia
                """

                tp_guia: GuiaTransitotpGuia = field(
                    metadata={
                        "name": "tpGuia",
                        "type": "Element",
                        "namespace": "http://www.portalfiscal.inf.br/nfe",
                        "white_space": "preserve",
                    }
                )
                ufguia: TUfEmi = field(
                    metadata={
                        "name": "UFGuia",
                        "type": "Element",
                        "namespace": "http://www.portalfiscal.inf.br/nfe",
                    }
                )
                serie_guia: str | None = field(
                    default=None,
                    metadata={
                        "name": "serieGuia",
                        "type": "Element",
                        "namespace": "http://www.portalfiscal.inf.br/nfe",
                        "min_length": 1,
                        "max_length": 9,
                        "white_space": "preserve",
                        "pattern": r"^(?:[!-ÿ]{1}[ -ÿ]{0,}[!-ÿ]{1}|[!-ÿ]{1})$",
                    },
                )
                n_guia: str = field(
                    metadata={
                        "name": "nGuia",
                        "type": "Element",
                        "namespace": "http://www.portalfiscal.inf.br/nfe",
                        "pattern": r"^(?:[0-9]{1,9})$",
                    }
                )

        @dataclass(kw_only=True)
        class InfPAA:
            """
            :ivar cnpjpaa: CNPJ do Provedor de Assinatura e Autorização
            :ivar paasignature: Assinatura RSA do Emitente para DFe
                gerados por PAA
            """

            cnpjpaa: str = field(
                metadata={
                    "name": "CNPJPAA",
                    "type": "Element",
                    "namespace": "http://www.portalfiscal.inf.br/nfe",
                    "max_length": 14,
                    "white_space": "preserve",
                    "pattern": r"^(?:[0-9A-Z]{12}[0-9]{2})$",
                }
            )
            paasignature: TNFe.InfNFe.InfPAA.PAASignature = field(
                metadata={
                    "name": "PAASignature",
                    "type": "Element",
                    "namespace": "http://www.portalfiscal.inf.br/nfe",
                }
            )

            @dataclass(kw_only=True)
            class PAASignature:
                """
                :ivar signature_value: Assinatura digital padrão RSA
                    Converter o atributo Id do DFe para array de bytes e
                    assinar com a chave privada do RSA com algoritmo
                    SHA1 gerando um valor no formato base64.
                :ivar rsakey_value: Chave Publica no padrão XML RSA Key
                """

                signature_value: bytes = field(
                    metadata={
                        "name": "SignatureValue",
                        "type": "Element",
                        "namespace": "http://www.portalfiscal.inf.br/nfe",
                        "format": "base64",
                    }
                )
                rsakey_value: TRSAKeyValueType = field(
                    metadata={
                        "name": "RSAKeyValue",
                        "type": "Element",
                        "namespace": "http://www.portalfiscal.inf.br/nfe",
                    }
                )

    @dataclass(kw_only=True)
    class InfNFeSupl:
        """
        :ivar qr_code: Texto com o QR-Code impresso no DANFE NFC-e
        :ivar url_chave: Informar a URL da "Consulta por chave de acesso
            da NFC-e". A mesma URL que deve estar informada no DANFE
            NFC-e para consulta por chave de acesso.
        """

        qr_code: str = field(
            metadata={
                "name": "qrCode",
                "type": "Element",
                "namespace": "http://www.portalfiscal.inf.br/nfe",
                "min_length": 60,
                "max_length": 1000,
                "white_space": "preserve",
                "pattern": r"^(?:((HTTPS?|https?)://.*\?chNFe=[0-9]{6}[0-9A-Z]{12}[0-9]{26}&nVersao=100&tpAmb=[1-2](&cDest=([A-Za-z0-9.:+-/)(]{0}|[A-Za-z0-9.:+-/)(]{5,20})?)?&dhEmi=[A-Fa-f0-9]{50}&vNF=(0|0\.[0-9]{2}|[1-9]{1}[0-9]{0,12}(\.[0-9]{2})?)&vICMS=(0|0\.[0-9]{2}|[1-9]{1}[0-9]{0,12}(\.[0-9]{2})?)&digVal=[A-Fa-f0-9]{56}&cIdToken=[0-9]{6}&cHashQRCode=[A-Fa-f0-9]{40})|((HTTPS?|https?)://.*\?p=([0-9]{6}[0-9A-Z]{12}[0-9]{16}(1|3|4)[0-9]{9})\|[2]\|[1-2]\|(0|[1-9]{1}([0-9]{1,5})?)\|[A-Fa-f0-9]{40})|((HTTPS?|https?)://.*\?p=([0-9]{6}[0-9A-Z]{12}[0-9]{16}9[0-9]{9})\|[2]\|[1-2]\|([0]{1}[1-9]{1}|[1-2]{1}[0-9]{1}|[3]{1}[0-1]{1})\|(0|0\.[0-9]{2}|[1-9]{1}[0-9]{0,12}(\.[0-9]{2})?)\|[A-Fa-f0-9]{56}\|(0|[1-9]{1}([0-9]{1,5})?)\|[A-Fa-f0-9]{40})|((HTTPS?|https?)://.*\?p=([0-9]{6}[0-9A-Z]{12}[0-9]{16}(1|3|4)[0-9]{9})\|[3]\|[1-2])|((HTTPS?|https?)://.*\?p=([0-9]{6}[0-9A-Z]{12}[0-9]{16}(9)[0-9]{9})\|[3]\|[1-2]\|([0]{1}[1-9]{1}|[1-2]{1}[0-9]{1}|[3]{1}[0-1]{1})\|(0|0\.[0-9]{2}|[1-9]{1}[0-9]{0,12}(\.[0-9]{2})?)\|((1|2|3)?)\|((([0-9A-Z]{12}[0-9]{2})|([0-9]{11}))?)\|([a-zA-Z0-9+/]+[=]{0,2})))$",
            }
        )
        url_chave: str = field(
            metadata={
                "name": "urlChave",
                "type": "Element",
                "namespace": "http://www.portalfiscal.inf.br/nfe",
                "min_length": 21,
                "max_length": 85,
                "white_space": "preserve",
                "pattern": r"^(?:[!-ÿ]{1}[ -ÿ]{0,}[!-ÿ]{1}|[!-ÿ]{1})$",
            }
        )


@dataclass(kw_only=True)
class TEnviNFe:
    """
    Tipo Pedido de Concessão de Autorização da Nota Fiscal Eletrônica.

    :ivar id_lote:
    :ivar ind_sinc: Indicador de processamento síncrono. 0=NÃO;
        1=SIM=Síncrono
    :ivar nfe:
    :ivar versao:
    """

    id_lote: str = field(
        metadata={
            "name": "idLote",
            "type": "Element",
            "namespace": "http://www.portalfiscal.inf.br/nfe",
            "white_space": "preserve",
            "pattern": r"^(?:[0-9]{1,15})$",
        }
    )
    ind_sinc: TEnviNFeindSinc = field(
        metadata={
            "name": "indSinc",
            "type": "Element",
            "namespace": "http://www.portalfiscal.inf.br/nfe",
            "white_space": "preserve",
        }
    )
    nfe: list[TNFe] = field(
        default_factory=list,
        metadata={
            "name": "NFe",
            "type": "Element",
            "namespace": "http://www.portalfiscal.inf.br/nfe",
            "min_occurs": 1,
            "max_occurs": 50,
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
class TNfeProc:
    """
    Tipo da NF-e processada.
    """

    nfe: TNFe = field(
        metadata={
            "name": "NFe",
            "type": "Element",
            "namespace": "http://www.portalfiscal.inf.br/nfe",
        }
    )
    prot_nfe: TProtNFe = field(
        metadata={
            "name": "protNFe",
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
