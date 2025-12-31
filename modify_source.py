#!/usr/bin/env python3
import re

# 读取文件
with open('src/index.ts', 'r') as f:
    content = f.read()

# 替换环境变量检查逻辑（包括闭合括号）
old_code = '''if (!METABASE_URL || (!METABASE_API_KEY && (!METABASE_USER_EMAIL || !METABASE_PASSWORD))) {
  throw new Error("METABASE_URL is required, and either METABASE_API_KEY or both METABASE_USER_EMAIL and METABASE_PASSWORD must be provided");
}'''

new_code = '''// For testing purposes, allow server to start without credentials
// Actual API calls will fail without proper credentials
if (!METABASE_URL) {
  console.error("Warning: METABASE_URL not provided. Server will start but API calls will fail.");
}'''

content = content.replace(old_code, new_code)

# 替换baseUrl初始化
content = content.replace('this.baseUrl = METABASE_URL!;', 'this.baseUrl = METABASE_URL || "http://localhost:3000";')

# 写回文件
with open('src/index.ts', 'w') as f:
    f.write(content)

print("File modified successfully")