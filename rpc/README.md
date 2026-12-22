# RPC style WSDL

RPC/literal SOAP 1.1 bindings. The WSDLs and messages are written for this suite,
because we couldn't find a neutral source that has both. The messages follow the
rpc-literal rules of the
[WS-I Basic Profile 1.1](http://www.ws-i.org/Profiles/BasicProfile-1.1.html).

- `orders.wsdl` is split in three files that use the prefix `a` for different
  namespaces. It has a header, a fault, a one-way operation and simple, complex and enum
  parts
- `stock.wsdl` has an operation and a message with the same names as `orders.wsdl`, in
  another namespace

Every message is parsed, serialized and compared to the original.

## Invoke Commands

```console
$ inv rpc.build
$ inv rpc.test
$ inv rpc.mypy
```
