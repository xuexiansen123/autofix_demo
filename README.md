# autofix-demo

用于演示 GitHub Copilot Autofix / Agentic Autofix 的故意含漏洞 demo 项目。

## 包含的漏洞（CodeQL 可检出）

| 文件 | 函数 | 问题 |
|---|---|---|
| `app.py` | `get_user` | SQL 注入 |
| `app.py` | `read_report` | 路径遍历 |
| `app.py` | `backup_database` | 命令注入 |
| `app.py` | 模块级 `DB_PASSWORD` | 硬编码凭据 |

## 实操步骤

1. 推送到 GitHub（公共仓库可直接用 Copilot Autofix）：
   ```bash
   git init && git add . && git commit -m "demo: vulnerable app + codeql workflow"
   gh repo create autofix-demo --public --source=. --push
   ```
2. 等 Actions 中 CodeQL 工作流跑完（约 2~3 分钟）
3. 仓库页 → **Security → Code scanning alerts**，应出现 3~4 条告警
4. 打开一条告警（建议先选 SQL 注入）：
   - 个人仓库：点 **Generate fix**（Copilot Autofix）
   - 组织仓库（已启用 agentic autofix）：点 **Assign to Copilot**
5. 等待 AI 生成修复 → 得到 draft PR → 评审 diff → 合并
6. 回到告警页确认告警状态变为 fixed

注意：本仓库代码仅用于安全演示，请勿用于生产。
