# Documentation source MCP template

Этот каталог содержит только пример, а не активное подключение. Он не зависит
от конкретного coding agent: настройте эквивалентный MCP-коннектор отдельно
для Claude Code, Codex или другого используемого клиента. Скопируйте
нужную запись в локальный `.mcp.json` или добавьте сервер через Claude Code,
после чего отдельно подтвердите доступ.

Перед первым запросом зафиксируйте:

- целевой account, collection и allowlist;
- роль системы: source, destination или обе;
- разрешённые read/write capabilities;
- режим dry-run;
- точный retrieval-вопрос и лимит документов.

Credentials задаются только локальными environment variables. Не записывайте
реальный token в этот репозиторий. По умолчанию используйте read-only доступ;
write capabilities подключайте только для отдельно одобренного workflow.
