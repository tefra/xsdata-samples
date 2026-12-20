# [NF-e](https://www.nfe.fazenda.gov.br) - Brazilian electronic invoice v4.00

## Notes

- Schemas and sample from [nfelib](https://github.com/akretion/nfelib)
- `DFeTiposBasicos_v1.00.xsd` is a chameleon schema, it has no target namespace and
  inherits the namespace of `leiauteNFe_v4.00.xsd` through `xs:include`
- The sample covers the IBS/CBS tax reform fields that use those types
- `nfestatusservico4.wsdl` (SOAP 1.1 and 1.2 bindings) and `mdfestatusservico.wsdl`
  (SOAP 1.2 only) from [nfelib](https://github.com/akretion/nfelib)
- `nfe_status.xml` and `mdfe_status.xml` are SOAP 1.2 responses recorded from the SVRS
  homologation servers, from [RNFe](https://github.com/biuspoly/RNFe) (MIT)

## Invoke Commands

```console
$ inv nfe.build
$ inv nfe.test
$ inv nfe.mypy
```
