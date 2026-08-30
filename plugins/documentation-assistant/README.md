# Documentation Assistant plugin

The plugin keeps the interaction deliberately short:

1. Install or enable the plugin in Codex from this folder.
2. Ask in natural language to review, create, or update a document and supply the article or approved sources.
3. Read the proposed patch or draft.
4. Explicitly confirm that proposal before any change is applied.

Example:

```text
Проверь статью <ссылка или путь>. Сначала покажи предложения по изменениям.
```

The plugin does not add a custom UI button. Codex displays its normal approval control whenever an actual tool call needs approval; otherwise, confirming the proposal in chat is the required gate.

## Included guards

- blocks destructive shell commands, including `git push`, `git reset --hard`, recursive removal, and bulk delete;
- reminds the agent to require a preview and explicit confirmation before likely external write tools;
- blocks accidental edits to the repository's governance documents;
- requires a preview and explicit confirmation in its skill instructions.

These guards are intentionally conservative. They protect the default proposal-first flow; a separate, narrowly scoped publication integration must provide its own approved execution path.
