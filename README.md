# Hello Agency Canva Deck for Codex

Codex plugin and skill for building Hello Agency presentations from the shared AI-ready Canva master. It contains the complete layout catalog, frame inventory, text-risk rules, image workflow, and visual QA process.

## Install with Codex

Send this repository link to Codex and ask it to install the plugin with its dependencies:

**https://github.com/Hello-agency-hun/hello-template-skill**

Suggested prompt:

> Telepítsd a Codex plugint erről a repóról minden szükséges függőségével: https://github.com/Hello-agency-hun/hello-template-skill

Codex will register the `hello-agency` marketplace, install `hello-agency-template`, and request Canva authentication during installation. When Canva asks for authentication, use the account that has access to the `digital@helloagency` Canva workspace. Start a new Codex task after installation so the skill is loaded.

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

## Update

```powershell
codex plugin marketplace upgrade hello-agency
codex plugin add hello-agency-template@hello-agency
```
