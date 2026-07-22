# Hello Agency Canva Deck for Codex

Codex plugin and skill for building Hello Agency presentations from the shared AI-ready Canva master. It contains the complete layout catalog, frame inventory, text-risk rules, image workflow, and visual QA process.

## Install with Codex

Send this repository link to Codex and ask it to install the plugin with its dependencies:

**https://github.com/Hello-agency-hun/hello-template-skill**

Suggested prompt:

> Telepítsd a Codex plugint erről a repóról minden szükséges függőségével: https://github.com/Hello-agency-hun/hello-template-skill

Codex will register the `hello-agency` marketplace, install `hello-agency-template`, and request Canva authentication during installation. Canva is declared as a required app, so do not skip this connection step. When Canva asks for authentication, use the account that has access to the `digital@helloagency` Canva workspace. Restart Codex if prompted, then start a new task so both the skill and the connector tools are loaded.

CLI fallback:

```powershell
codex plugin marketplace add Hello-agency-hun/hello-template-skill
codex plugin add hello-agency-template@hello-agency
```

## Use

Invoke the skill explicitly:

```text
Use $canva-build-hello-agency-deck to create a Hello Agency presentation from this brief: …
```

The normal workflow is content-first: draft and approve the complete text deck, save it, then generate/upload imagery and replace the seeded frames in a second pass.

## Included dependencies

- Canva connector metadata in `.app.json`, with authentication requested on installation by the marketplace policy.
- The complete `canva-build-hello-agency-deck` skill and all referenced knowledge files.
- No Python, Node.js, or third-party package installation is required for normal use.
- Browser-assisted recovery and image generation use capabilities bundled with Codex when needed.

Authentication cannot be transferred through Git. Each colleague must authorize Canva once with an account that already has access to the Hello Agency workspace.

## If Canva is unavailable in the current task

The message `Canva connector is not available in this session` usually means the task was opened before installation/authentication completed, the plugin is disabled, or Apps/Connectors are disabled by local or workspace settings.

1. Open **Plugins** in Codex and verify that **Hello Agency Canva Deck** is installed and enabled.
2. Complete or reconnect Canva authentication with the Hello Agency workspace account.
3. Verify that Apps/Connectors are enabled in Codex settings and allowed by workspace policy.
4. Restart Codex, then create a new task. Existing tasks do not reliably acquire newly installed connector tools.
5. Retry the request; the skill will verify access to the shared AI-ready master before editing.

## Update

```powershell
codex plugin marketplace upgrade hello-agency
codex plugin add hello-agency-template@hello-agency
```
