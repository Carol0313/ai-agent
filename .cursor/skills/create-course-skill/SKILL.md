---
name: create-course-skill
description: 为本学习仓库新增或改进 Agent Skill 与 Rule。当用户说新增 skill、写技能文件、把某个学习流程固化成 skill 时使用。
---

# 创建课程 Skill

## 位置

项目技能放在 `.cursor/skills/<skill-name>/SKILL.md`。

## 写法

- `name` 只用小写字母、数字和连字符
- `description` 用第三人称，写清做什么、何时用
- 正文短、可执行，细节链到教程或实验文件
- 一个 skill 只解决一类任务

## 新增后

1. 在 `资料/技能索引.md` 增加一条
2. 用一个真实用户口令检查 description 是否能触发
3. 确认没有把密钥或过时的一次性信息写进去
