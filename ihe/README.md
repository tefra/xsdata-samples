# [IHE ITI](https://profiles.ihe.net/ITI) - Health record exchange

The web services of the IHE IT Infrastructure profiles for sharing patient documents and
identities, built on HL7 v3, ebXML RegRep 3.0 and WS-Addressing.

## Notes

- Auto generated models and services with clusters style and compound fields from 13
  WSDL files, for the XDS.b, XCA, XCPD, PIXV3, PDQV3 and RMU profiles, and the RMD
  schema
- 9 WSDL files are left out. `XCDR` isn't well-formed, `HPD`, `RFD`, `RMD` and
  `XCPDInitiatingGateway` include files from paths that don't exist, and `SVS` would
  duplicate all the HL7 datatypes in a second namespace
- The samples are the official examples with a message of these services and schemas,
  SOAP envelopes with WS-Addressing headers and plain payloads. The ones that don't
  validate against the schemas are skipped
- The rest of the examples aren't well-formed, or their schema is broken or not in the
  repository
- The output is validated against the schemas and has the same elements as the sample,
  in the same order

## Sources

Included as a git submodule:

- [IHE/ITI-Info](https://github.com/IHE/ITI-Info), the WSDL files, schemas and examples,
  CC BY 4.0

## Invoke Commands

```console
$ inv ihe.build
$ inv ihe.test
$ inv ihe.mypy
```
