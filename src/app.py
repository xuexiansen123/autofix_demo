"""
autofix-demo: 用于演示 GitHub Copilot Autofix / Agentic Autofix 的故意含漏洞应用。
CodeQL 默认查询即可扫出以下问题：
  1. SQL 注入 (sql injection)
  2. 路径遍历 (path traversal)
  3. 硬编码凭据 (hardcoded credential)
  4. 命令注入 (command injection)
"""
import os
import sqlite3
import subprocess

# 漏洞 3: 硬编码凭据
DB_PASSWORD = "s3cr3t_P@ssw0rd!"


def get_user(username):
    """漏洞 1: SQL 注入 —— 字符串拼接构造 SQL"""
    conn = sqlite3.connect("app.db")
    cursor = conn.cursor()
    query = "SELECT * FROM users WHERE name = '" + username + "'"
    cursor.execute(query)
    return cursor.fetchone()


def read_report(filename):
    """漏洞 2: 路径遍历 —— 用户输入直接拼进文件路径"""
    base_dir = "/var/app/reports"
    filepath = os.path.join(base_dir, filename)
    with open(filepath, "r") as f:
        return f.read()



if __name__ == "__main__":
    print(get_user("admin"))
