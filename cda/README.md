# [CDA](https://hl7.org/cda) - HL7 Clinical Document Architecture

The HL7 standard for clinical documents, release 2.0 with the approved SDTC extensions.

## Notes

- Auto generated models with clusters style from `CDA_SDTC.xsd`
- The samples are the files with a `ClinicalDocument` in the two repositories. They're
  examples made by HL7 and its members, with fictitious patients
- 15 of the 32 are skipped. 12 are excerpts, without namespaces or required parts, and 3
  are full documents that don't validate against the schema
- The output is validated against the schema and has the same elements as the sample, in
  the same order

## Sources

Included as git submodules:

- [HL7/CDA-core-2.0](https://github.com/HL7/CDA-core-2.0), the schemas and the base
  examples. The schemas are copyright Health Level Seven, BSD style license
- [HL7/C-CDA-Examples](https://github.com/HL7/C-CDA-Examples), CC0 1.0

## Invoke Commands

```console
$ inv cda.build
$ inv cda.test
$ inv cda.mypy
```
