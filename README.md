# chromadb-orjson
A trivial patch that replaces the orjson package in chromadb with implementation from the stdlib.

## Installation
This package replaces the original `orjson` package in `chromadb-client`’s dependency chain.

### uv
```shell
uv add git+https://github.com/Kirill-Lekhov/chromadb-orjson.git
# or with commit hash
uv add git+https://github.com/Kirill-Lekhov/chromadb-orjson.git@7050708
```
