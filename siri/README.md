# [SIRI](https://github.com/TransmodelEcosystem/SIRI) - Service Interface for Real-time Information

The CEN standard for real-time public transport data, included as a git submodule.
Copyright SIRI, CEN, Crown Copyright.

## Notes

- Auto generated models with clusters style from the RPC style `siri_wsProducer.wsdl`,
  with 21 operations
- All 96 official example messages are parsed, serialized and validated against the
  schema
- `samples` has 6 RPC style SOAP messages: check status, stop monitoring and vehicle
  monitoring requests and responses. The official examples aren't SOAP, so we split
  their content into the message parts of the WSDL. `Status` and `MoreData` of the plain
  service deliveries are left out, there is no part for them
- The content of the SOAP messages is also validated against the official `wsdl_model`
  schemas

## Invoke Commands

```console
$ inv siri.build
$ inv siri.test
$ inv siri.mypy
```
