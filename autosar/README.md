# AUTOSAR [Foundation](https://www.autosar.org/standards/foundation/)

## Notes

The schema is `AUTOSAR_00054_COMPACT.xsd` of the R25-11
[XML Schema Supplement](https://www.autosar.org/fileadmin/standards/R25-11/FO/AUTOSAR_FO_TR_XMLSchemaSupplement.zip).

This suite is following some unique patterns with a lot of naming conflicts and inner
types. Also demonstrates most likely a bug in mypy that doesn't allow an outer class
sharing the same name with an inner class.

- Auto generated models
- Verify bindings from the samples

## Samples

`samples` has the official R25-11 model files under 200 KB, unmodified. See
`samples/disclaimer.txt` for the terms of use.

- [AI specification](https://www.autosar.org/fileadmin/standards/R25-11/CP/AUTOSAR_CP_MOD_AISpecification.zip)
- [AI specification examples](https://www.autosar.org/fileadmin/standards/R25-11/CP/AUTOSAR_CP_MOD_AISpecificationExamples.zip)
- [Foundation blueprints](https://www.autosar.org/fileadmin/standards/R25-11/FO/AUTOSAR_FO_MOD_GeneralBlueprints.zip)
- [Adaptive Platform blueprints](https://www.autosar.org/fileadmin/standards/R25-11/AP/AUTOSAR_AP_MOD_GeneralBlueprints.zip)
- [General definitions](https://www.autosar.org/fileadmin/standards/R25-11/FO/AUTOSAR_FO_MOD_GeneralDefinitions.zip)

`MyECU.ecuc.arxml` is an older ECU configuration for schema 4.1.2.

## Invoke Commands

```console
$ inv autosar.build
$ inv autosar.test
$ inv autosar.mypy
```
