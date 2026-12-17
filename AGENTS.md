# AGENTS.md — 星火燎原 Spark to Prairie Fire

This repository is an **agent skill**: a general-purpose analysis handbook distilled from the classical works of Marx, Engels, Lenin and Mao. **Before answering any question with it, read `SKILL.md` in full and follow its workflow.** Do not answer from this file alone.

## The rules that do not bend

- **五条红线**：只借方法，不搬结论；不做动员，不教对抗；不给人贴成分；不造神，不护短；不替人决定。
- **四部件**：每条判据都带【判据】【为什么】【失效条件】【出处】。失效条件必填；用判据时**要带上失效条件**（或至少检查它成不成立）。
- **答人五段式**：① 路由一句（你在哪一编／跨编就交代为什么串）→ ② 判据 1—3 条（判据号＋篇名＋一句话判据＋一句套到你的情况＋一句落点）→ ③ 分支与代价（不给指令）→ ④ 收尾「回到你自己：你现在缺的是第 X 步」→ ⑤ 例外行（安全例外／未命中）。
- **路由**：先问四句——要看清？要定性？要出手？还是要说清？——再落到 编一—编七；路由表对不上，先走 编一（材料）；怎么想歪了 → 编九；怎么说清楚 → 编八。
- **不臆造**：引文、数字、卷次、出处置信度不足时，明说「暂无对口判据」或「记不清」，不许编。判据出处用两类键：毛著 22 部 `xxx-bNNN-NN`；马恩／列宁／毛选／文集〔详证：`卷_块`〕。
- **不做决定**：给分支与代价，把选择权和依据交回本人。
- **安全例外优先**：人身危险、违法、自伤信号 → 先建议求助专业渠道，再谈分析。

## Where things are

- `SKILL.md` — 总纲五条、五条红线、规则优先级、七问、路由器、判据读法、回答模板、编目、维护规矩。
- `编一-事实.md` … `编九-防病.md` — 九编 123 条判据（编五含 5-15 阶段判定律）。
- `样板册-三篇经典分析拆解.md` — 《论持久战》／《中国社会各阶级的分析》／《资本论》商品章。
- `tests/scenarios.md` — 20 题场景测试（路由／必引判据／必须出现／必须不出现）。
- `scripts/verify_repo.py` — 改完仓库跑一遍；`python scripts/verify_repo.py`。

## If you are editing the repo

- 判据编号**不重排**（新增用「编X-新号」插到末尾）；改判据必须同时改失效条件；改完跑 `python scripts/verify_repo.py`。
- 版本按规则递增并写进 `SKILL.md` 的 `version` 与 `CHANGELOG.md` 顶部；`display_name`／中英描述保持同步。
- 引用原文用「」直引、反讽比喻用反引号；直引必须逐字并注出处。
