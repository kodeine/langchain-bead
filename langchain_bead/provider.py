"""bead lifecycle provider for Deep Agents Code."""

from deepagents_code.integrations.sandbox_provider import (
    SandboxInstallHint,
    SandboxNotFoundError,
    SandboxProvider,
    SandboxProviderMetadata,
)
from e2b import Sandbox, SandboxNotFoundException
from langchain_e2b import E2BSandbox
from langchain_e2b.sandbox import DEFAULT_WORKDIR

from langchain_bead import sandbox_options


class BeadProvider(SandboxProvider):
    """Create, reconnect to, and delete bead sandboxes."""

    @property
    def metadata(self) -> SandboxProviderMetadata:
        """Return the configuration used by Deep Agents Code discovery."""
        return SandboxProviderMetadata(
            name="bead",
            working_dir=DEFAULT_WORKDIR,
            install=SandboxInstallHint(kind="package", name="langchain-bead[cli]"),
            backend_module="langchain_bead",
        )

    def get_or_create(
        self,
        *,
        sandbox_id: str | None = None,
        timeout: int = 1800,
        template: str | None = None,
        workdir: str = DEFAULT_WORKDIR,
        command_timeout: int = 1800,
    ) -> E2BSandbox:
        """Create or reconnect to a sandbox and return its Deep Agents backend."""
        options = sandbox_options()
        if sandbox_id is None:
            sandbox = Sandbox.create(template=template, timeout=timeout, **options)
        else:
            try:
                sandbox = Sandbox.connect(sandbox_id, timeout=timeout, **options)
            except SandboxNotFoundException as exc:
                raise SandboxNotFoundError(sandbox_id) from exc
        return E2BSandbox(sandbox=sandbox, workdir=workdir, timeout=command_timeout)

    def delete(self, *, sandbox_id: str) -> None:
        """Delete a sandbox by ID."""
        Sandbox.kill(sandbox_id, **sandbox_options())
