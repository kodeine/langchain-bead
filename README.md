# langchain-bead

Run commands and work with files on a bead sandbox from LangChain Deep Agents.

## Install

```bash
pip install langchain-bead
```

Set `BEAD_API_KEY` to your [bead API key](https://docs.bead.run/).

## Run a command

```python
from e2b import Sandbox
from langchain_bead import E2BSandbox, sandbox_options

with Sandbox.create(timeout=300, **sandbox_options()) as sandbox:
    backend = E2BSandbox(sandbox=sandbox)
    result = backend.execute("printf 'Hello from bead\\n'")
    print(result.output)
```

Pass the same backend as `backend=backend` to `create_deep_agent` while the
sandbox is open. For async code, use `AsyncSandbox` and `AsyncE2BSandbox`.

## Deep Agents Code

Use Python 3.14 with Deep Agents Code.

```bash
dcode --install 'langchain-bead[cli]' --package
dcode --sandbox bead
```
