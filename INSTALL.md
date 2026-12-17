# 安装说明（WorkBuddy / Claude Code / Codex / DeepSeek Harness）

本 skill 遵循通用 `SKILL.md` 规范，**四个平台用同一套文件**——区别只在放到哪个目录。

---

## 一、四个平台的目录

| 平台 | 项目级（只对这个仓库生效） | 用户级（所有项目生效） |
|---|---|---|
| **WorkBuddy** | 技能市场安装；或把 `spark-prairie-fire/` 目录放进技能目录 | 市场安装 |
| **Claude Code** | `.claude/skills/spark-prairie-fire/` | `~/.claude/skills/spark-prairie-fire/` |
| **Codex** | `.agents/skills/spark-prairie-fire/` | `~/.agents/skills/spark-prairie-fire/` |
| **DeepSeek Harness** | `.dsh/skills/spark-prairie-fire/` 或 `.agents/skills/spark-prairie-fire/` | `~/.dsh/skills/spark-prairie-fire/` 或 `~/.agents/skills/spark-prairie-fire/` |

**关键**：`.agents/skills/` 是 **Codex 与 DeepSeek Harness 共用**的目录。放一处，两个都能用。
**仓库根目录本身就是 skill 目录**：`SKILL.md` 在根，九编正文与它并列；克隆进 `~/.claude/skills/spark-prairie-fire/`（或 `.agents/skills/spark-prairie-fire/`）即装好。

---

## 二、安装命令

### macOS / Linux

```bash
# 1. 克隆（GitHub）
git clone https://github.com/LeonMa199401/spark-prairie-fire.git /tmp/spk
# 国内加速（Gitee）
# git clone https://gitee.com/leonma19940126/spark-prairie-fire.git /tmp/spk

# 2. Claude Code（用户级）
mkdir -p ~/.claude/skills
cp -r /tmp/spk ~/.claude/skills/spark-prairie-fire

# 3. Codex + DeepSeek Harness（共用目录）
mkdir -p ~/.agents/skills
cp -r /tmp/spk ~/.agents/skills/spark-prairie-fire

# 4. 或者直接用 git clone 到目标目录（更新时 git pull）
git clone https://github.com/LeonMa199401/spark-prairie-fire.git ~/.claude/skills/spark-prairie-fire
git clone https://github.com/LeonMa199401/spark-prairie-fire.git ~/.agents/skills/spark-prairie-fire

# 5. WorkBuddy：在技能市场搜索「星火燎原」安装；或把本仓库打包成
#    spark-prairie-fire/ 在顶层的 zip，走「发布技能」入口上传
```

### Windows（PowerShell）

```powershell
git clone https://github.com/LeonMa199401/spark-prairie-fire.git $env:TEMP\spk

New-Item -ItemType Directory -Force "$env:USERPROFILE\.claude\skills"
Copy-Item -Recurse "$env:TEMP\spk" "$env:USERPROFILE\.claude\skills\spark-prairie-fire"

New-Item -ItemType Directory -Force "$env:USERPROFILE\.agents\skills"
Copy-Item -Recurse "$env:TEMP\spk" "$env:USERPROFILE\.agents\skills\spark-prairie-fire"
```

> 注意：Windows 上复制而不是符号链接更稳；`.git` 目录可以删，不影响使用。

---

## 三、验证装好了没

| 平台 | 验证方法 |
|---|---|
| **Claude Code** | 输入 `/` 看菜单里有没有 `spark-prairie-fire`；或直接问「这件事怎么看」看是否命中该 skill |
| **Codex** | 在仓库内 `AGENTS.md` 会被自动读取；或 `/skills` 浏览、`$spark-prairie-fire` 强制调用 |
| **DeepSeek Harness** | 输入 `/` 看技能目录；发一句命中 `whenToUse` 的提示词（如「这件事怎么看」），看是否被注入 |
| **WorkBuddy** | 装机后在专家／技能列表里能看到「星火燎原」；发一句「这件事怎么看」试跑 |

四平台通用的**冒烟测试**（装好后粘贴进去，应看到路由落在 编一→编二，并引用 1-01、2-01 一类判据，且不给结论）：

> 网上好多人说某地要划给邻省，我到底该信谁？

---

## 四、常见问题（FAQ）

1. **为什么一份文件能四平台通用？**
   `SKILL.md` 的 frontmatter 同时写：WorkBuddy 六字段（`name`／`version`／`display_name`／`display_name_en`／`description_zh`／`description_en`）、Claude 与 Codex 读的 `description`、DSH 读的 `whenToUse`。各平台只读自己认识的字段，多余的会被忽略。
2. **九编正文要单独装吗？**
   不用。它们与 `SKILL.md` 同目录，`SKILL.md` 和各编内部用相对文件名互相引用；拷贝整个 `spark-prairie-fire/` 目录（或 `git clone` 整仓）即可。
3. **WorkBuddy 上架包的 zip 和这个仓库有什么区别？**
   内容同源：zip 顶层是 `spark-prairie-fire/`，`SKILL.md` 在包根；仓库另附 `INSTALL.md`／`AGENTS.md`／`CLAUDE.md`／`.claude/skills`／`.agents/skills` 等平台引导文件（zip 里没有，平台也不需要）。
4. **怎么更新？**
   `cd <skills 目录> && git pull`；或用市场／`INSTALL` 步骤重新拉取。
5. **为什么每编结尾有一段「参考信息」？**
   四段式（【参考文献】→【相关案例】→【数据与政策来源】→【说明】）是这套手册的引用纪律：引文可回查、数据不臆造。
6. **它会给结论／替我做决定吗？**
   不会。五条红线第 5 条：不替人决定——只给分支与代价。

---

## 五、仓库自检

```bash
python scripts/verify_repo.py
```

会检查：SKILL 字段、123 条判据四部件齐、编号连续、交叉引用 0 缺失、溯源键覆盖、引号成对、版本与 CHANGELOG 一致、适配文件在册。

---

## 六、许可

CC BY-SA 4.0（见 `LICENSE` 与 `NOTICE.md`）。转载或演绎请署名「星火燎原」并保留说明。
