# 星火燎原 Spark to Prairie Fire

**把马恩列毛四位大师「怎么想问题」的方法，拆成一条能照着走的流水线。**

> 星星之火，可以燎原。

一套通用分析手册 skill：**123 条带失效条件的判据**、**七问一条线**（事实→定性→矛盾→根源→形势→策略→检验）＋ **两横切编**（表达·防病），另附三篇经典分析样板与 20 题场景测试。一份 `SKILL.md` ＋ 九编正文，**WorkBuddy ／ Claude Code ／ Codex ／ DeepSeek Harness 四平台同一套文件通吃**。

- GitHub：https://github.com/LeonMa199401/spark-prairie-fire
- Gitee：https://gitee.com/leonma19940126/spark-prairie-fire
- English edition：https://github.com/LeonMa199401/spark-prairie-fire-en
- PDF 版：[spark-prairie-fire-v1.3.4.pdf](spark-prairie-fire-v1.3.4.pdf)（77 页 · 与网页版同源）

---

## 它是什么

一颗星火（一个现象、一句说法、一件难事）进来，烧出一条从事实到出手的判断链（燎原）出去。

- 它不替你下结论——结论你自己下；
- 它管的是：**这件事该从哪看、先看什么、容易看漏什么**；
- 每条判据四部件：**判据 ／ 为什么 ／ 失效条件 ／ 出处**——失效条件必填，这是防教条化的最后一道闸；
- 答人五段式：路由一句 → 判据 1—3 条（号＋篇名＋一句判据＋套到你的情况＋一句落点）→ 分支与代价 → 收尾「回到你自己」→ 例外行。

**五条红线**：

1. 只借方法，不搬结论
2. 不做动员，不教对抗
3. 不给人贴成分
4. 不造神，不护短
5. 不替人决定

---

## 七问一条线

| 问 | 编 | 这一步要回答什么 |
|---|---|---|
| 1 | **编一·事实**（15 条） | 我手上是事实还是说法？还缺什么材料？ |
| 2 | **编二·定性**（15 条） | 这是谁的事？谁得利、谁担成本、谁只是看客？ |
| 3 | **编三·矛盾**（12 条） | 一堆问题里，哪个是结子？ |
| 4 | **编四·根源**（13 条） | 这个结构怎么来的、替谁干活？ |
| 5 | **编五·形势**（15 条） | 往哪走？现在到了哪个阶段？ |
| 6 | **编六·策略**（13 条） | 现在该干什么、先干什么、不干什么？ |
| 7 | **编七·检验**（13 条） | 我判得对不对？错了怎么改？ |
| 横 | **编八·表达**（14 条） | 怎么把判断说出去、让人听得懂？ |
| 横 | **编九·防病**（13 条） | 我可能在哪里想歪？ |

合计 **123 条**：15 ／ 15 ／ 12 ／ 13 ／ 15 ／ 13 ／ 13 ／ 14 ／ 13。

**路由器**：先问四句——要看清？要定性？要出手？还是要说清？——再落到对应编；路由表对不上，先走编一（先问能不能信、还缺什么材料）。

---

## 它怎么答（五段式 · 样例）

> 问题：35 岁被裁了，手上 20 万，回去读书还是开个小店？

- **路由**：你在编三→编六——这是「选一条路」的问题，先找结子，再定打法。
- **判据 3-01 主要矛盾（四款）**：先列出你手上的约束（钱／时间／家里），问一句「哪一个一解决，别的就顺了」——那就是结子。
- **判据 6-01 三对一四对一**：把可投入的资源集中到一件事上，别两头下注（失效条件：资源不足三比一时，先攒条件，不出手）。
- **分支与代价**：读书——要付两年时间＋学费，换来换轨资格；开店——要付 20 万＋试错，换来现金流。
- **回到你自己**：你现在缺的是第 1 步——把三条约束写下来排序。
- （本文不替你选。）

---

## 四平台安装

| 平台 | 装哪 | 说明 |
|---|---|---|
| **WorkBuddy** | 技能市场安装 | 上架包 `spark-prairie-fire/SKILL.md` 在包根、六字段齐 |
| **Claude Code** | `~/.claude/skills/spark-prairie-fire/`（或项目 `.claude/skills/`） | 仓库自带 `.claude/skills/` 指针 |
| **Codex** | `~/.agents/skills/spark-prairie-fire/`（或项目 `.agents/skills/`） | 仓库根 `AGENTS.md` 自动生效 |
| **DeepSeek Harness** | `~/.dsh/skills/spark-prairie-fire/` 或 `.agents/skills/` | frontmatter 含 `whenToUse` |

**四平台为什么一份文件够用**：`SKILL.md` 的 frontmatter 同时带 WorkBuddy 六字段（`name`／`version`／`display_name`／`display_name_en`／`description_zh`／`description_en`）＋ Claude／Codex 读的 `description` ＋ DSH 读的 `whenToUse`；各平台只读自己认识的字段、忽略多余字段。九编正文在仓库根与 `SKILL.md` 并列，相对引用全部有效。

安装命令、验证方法、常见问题见 [INSTALL.md](INSTALL.md)。

```bash
# Claude Code（用户级）
git clone https://github.com/LeonMa199401/spark-prairie-fire.git ~/.claude/skills/spark-prairie-fire

# Codex / DeepSeek Harness（共用目录）
git clone https://github.com/LeonMa199401/spark-prairie-fire.git ~/.agents/skills/spark-prairie-fire

# 国内：把域名换成 https://gitee.com/leonma19940126/spark-prairie-fire.git
```

---

## 仓库结构

```
spark-prairie-fire/
├── SKILL.md                    总纲、红线、优先级、路由器、四部件体例、回答模板
├── 编一-事实.md  …  编九-防病.md   九编 123 条判据（每条：判据／为什么／失效条件／出处）
├── 样板册-三篇经典分析拆解.md       《论持久战》／《中国社会各阶级的分析》／《资本论》商品章
├── tests/scenarios.md          20 题场景测试（路由／必引判据／必须出现／必须不出现）
├── AGENTS.md  CLAUDE.md        Codex／Claude Code 入口说明（读 SKILL.md 全文）
├── .claude/skills/…  .agents/skills/…   项目级指针 skill（克隆到项目目录即触发）
├── INSTALL.md                  四平台安装与验证
├── scripts/verify_repo.py      仓库自检（判据四部件／编号／引用／引号／版本一致）
├── .github/workflows/verify.yml  GitHub Actions 自检
├── CHANGELOG.md  CHECKLIST.md  REVIEW.md  NOTICE.md  LICENSE
```

---

## 来源与溯源

- **语料**：四大师蒸馏池 8,955 条 → 批 1 取 1,888 → 建议主条 137 → 同源去重合并 122 → v1.3.0 补 5-15 阶段判定律 → **123 条**。
- **出处两类键**：毛著 22 部（卷69）用 `xxx-bNNN-NN`；马恩／列宁／毛选／文集用〔详证：`卷_块`〕（「块」是分卷内的分块号，**不是卷号**）。
- **抽查**：20 处引文／卷次／史例回详证逐条核对（含「马恩 29 卷起 书内卷次＝文件卷次−2」的换算），全部对上。
- **四段式参考信息**：每编文末【参考文献】→【相关案例】→【数据与政策来源】→【说明】齐备。

---

## 质检与版本

- 当前 **v1.3.4**（2026-12-18）：中英各 20 题测试（均 20/20 通过）；测试库 S5／S9 两处括注按判据原文更正。
- v1.3.3（2026-12-18）：多版本六维全量质检（中文上架包／中文通用仓／英文通用仓／英文上架包）——P1 1 条、P2 3 条、P3 6 条**全部改掉**；英文版改出 18 件上架包，补 11 条失效／误用标签与引文译文声明。
- v1.3.2（2026-12-18）：六维全量质检（决策／执行／操作／输出逻辑性＋内容准确性＋结构合理性）——P1 9 条、P2 12 条、P3 3 条**全部改掉**；新增 5-15 阶段判定律；测试题 7 处改配；49 条缺键出处补齐；红线 2／3 与字面判据的冲突用〔通用译法〕落定。
- 版本链：1.0.0（批 2）→ 1.1.0（批 3）→ 1.2.0（批 4）→ 1.2.1（批 5）→ 1.3.0（六维质检修订）→ 1.3.1（落点体例）→ 1.3.2（通用版同步）→ 1.3.3（多版本六维质检修订）→ **1.3.4（20 题测试＋括注更正）**。
- 本地自检：`python scripts/verify_repo.py`；GitHub Actions 每次 push 同跑。

---

## 边界

- 它不回答「这个局面具体怎么办」的答案——只回答「不管什么局面，从哪下手」的算法。
- 不构成法律、医疗、心理或投资建议；涉及具体纠纷与危机，请找对应专业渠道。
- 不替任何人做决定；不指导违法、暴力或对抗行动。

---

## English summary

**Spark to Prairie Fire** is a general-purpose thinking skill distilled from the classical works of Marx, Engels, Lenin and Mao. A seven-step analysis chain (facts → who → contradiction → roots → situation → strategy → test) plus two cross-cutting appendices (expression, self-check), with **123 criteria** — every criterion carries a mechanism, a failure condition and a source. Method only: no conclusions transplanted, no mobilization, no decisions made for you. One `SKILL.md` works on WorkBuddy, Claude Code, Codex and DeepSeek Harness; see [INSTALL.md](INSTALL.md).

**Install (Claude Code):** `git clone https://github.com/LeonMa199401/spark-prairie-fire.git ~/.claude/skills/spark-prairie-fire`
**Install (Codex / DeepSeek Harness):** `git clone https://github.com/LeonMa199401/spark-prairie-fire.git ~/.agents/skills/spark-prairie-fire`

---

## License

CC BY-SA 4.0 — see [LICENSE](LICENSE) and [NOTICE.md](NOTICE.md).
