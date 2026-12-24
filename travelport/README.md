# Travelport: GDS

## Universal [AIR Schema](https://support.travelport.com/webhelp/uapi/uAPI.htm#Air/Air_Schema_Overview.htm)

- Auto generated models and services from the `air_v52_0/Air.wsdl`
- Serialization test for `LowFareSearchReq` sample from json -> python -> xml
- Round trip tests for a SOAP request with a header and a SOAP fault response

The given schema is an excellent example for grouping together multiple root models, and
mixing namespaces.

## Invoke Commands

```console
$ inv travelport.build
$ inv travelport.test
$ inv travelport.mypy
```
