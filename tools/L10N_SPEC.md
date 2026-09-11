# CSP Wiki 汉化规范 v1.0

> 适用仓库：`acc-extension-config.wiki`（AssettoCN 中文镜像）
> 状态：**现行**（2026-09-09 制定，Linear [ASS-71]）
> 执行工具：`tools/wiki_l10n.py`（Linear [ASS-72]，本规范的机器校验实现）

---

## 1. 目的与范围

本规范约束 CSP wiki 中文版的全生命周期：文件命名、元数据、翻译规则、同步检测、分支工作流。所有 `locale/zh-CN/` 下的页面**必须**遵守；校验不通过的页面不得合入 `mastercn`。

## 2. 仓库与分支模型

| Remote | 仓库 | 用途 |
| -- | -- | -- |
| `origin` | ac-custom-shaders-patch/acc-extension-config.wiki | 上游英文源（只读） |
| `origincn` | AssettoCN/acc-extension-config.wiki | 中文发布仓库 |

```
origin/master → master（同步上游，不直改）
                  ↓ merge
               dev_cn（翻译开发，所有汉化提交在此）
                  ↓ 验证通过后 merge
               mastercn → push origincn（线上 GitHub wiki）
```

## 3. 文件组织与命名

**机制（2026-09-11 线上实测修正）**：GitHub wiki 的**页面 URL** 按文件名扁平化（`wiki/首页` → 200，`wiki/locale/zh-CN/首页` → 404）；但**侧栏/页脚按 git 仓库内真实路径就近解析**：中文页（`locale/zh-CN/` 下）渲染 `locale/zh-CN/_Sidebar.md` 与 `_Footer.md`，英文页（根目录）渲染根 `_Sidebar.md` 与 `_Footer.md`。两组件独立生效，互不影响。

**规则**：

1. 中文页一律放 `locale/zh-CN/<页面名>.md`，页面名使用中文：`<中文前缀>-–-<中文标题>.md`
2. 分隔符沿用上游 en dash：`–`（U+2013），与英文页 `Cars-–-Lights` 中的破折号一致
3. **双侧栏制**：根 `_Sidebar.md`（英文导航，含顶部语言切换行 `| [English](Home) | [中文](首页) |`）+ `locale/zh-CN/_Sidebar.md`（中文导航，含同样的切换行）。**中文侧栏与英文侧栏严格一一对应**：节结构、条目顺序、条目数量镜像英文版，英文侧栏没有的条目不得添加（语言切换行除外）；英文侧栏新增条目时，中文侧栏同步跟进（页面已译则加链接，未译则留待翻译后补）。`wiki_l10n.py check` 的侧栏完整性检查覆盖两组件
4. 双页脚制：根 `_Footer.md` 为「英文 + · 中文反馈」双语一行；`locale/zh-CN/_Footer.md` 为纯中文一行，链接指向 AssettoCN 仓库（勿指个人 fork）
5. 上游同步合并侧栏的策略：根侧栏保留上游全部新增行 + 语言切换行始终置顶；中文侧栏独立维护，不参与上游合并
6. 非 `.md` 文件（工具、本规范）放 `tools/`，wiki UI 不渲染

> ⚠️ 历史勘误：本规范 v1.0 初版曾判定 `locale/zh-CN/_Sidebar.md` 为「拍平后同名冲突、永不生效的死文件」并删除（ASS-73）——该结论源于未在中文页上实测的错误推断，2026-09-11 经线上实验证伪并恢复。

## 4. 元数据头 v1.0

每个中文页在 **H1 之后、正文之前**必须有 4 行必填 + 1 行可选的引用块，行尾两个空格（markdown 硬换行）：

```markdown
# 车辆 – 灯光

> 汉化标题：车辆 – 灯光  
> 原文页面：Cars-–-Lights  
> 原文锚点：01b0f5a  
> 汉化时间：2026-09-09T12:00:00+08:00  
> 译注：可选，单行，无则整行省略
```

| 字段 | 必填 | 格式 | 说明 |
| -- | -- | -- | -- |
| 汉化标题 | ✅ | 中文，与 H1 一致 | 展示用 |
| 原文页面 | ✅ | 英文文件名 slug（去 `.md`） | **机器校验硬锚点**，必须精确匹配根目录实际文件名（含 `–` 和大小写） |
| 原文锚点 | ✅ | 7 位短 commit hash | 翻译所基于的英文页最后提交，获取：`git log -1 --format=%h -- "<slug>.md"`（master 分支） |
| 汉化时间 | ✅ | ISO 8601，统一 `+08:00` | 本次翻译完成时间 |
| 译注 | ⬜ | 单行 | 术语取舍、原文勘误等 |

**v1.0 相对 v0 的关键变更**：

- 「原文标题」三种混写格式（标题式/slug 式/错标）→ 统一为「原文页面」slug 硬锚点
- 两个时间戳（手工维护、4 种时区格式）→ 「原文锚点」commit hash（客观、不可忘更）+ 单一 ISO 汉化时间
- 旧头迁移由 `wiki_l10n.py fix` 自动完成，禁止手工改写

## 5. 漂移检测原理

上游英文页每次提交 → 该文件最后 commit hash 改变 → 与中文页「原文锚点」不一致 → 判定**翻译落后**。

```
中文页.原文锚点 == git log -1 --format=%h -- <原文页面>.md   → 同步
中文页.原文锚点 != 上述 hash                                 → 落后，需重译该页差异
```

时间戳不再参与判定（rebase/合并会改变提交时间，hash 不会）。

## 6. 翻译规则

1. **唯一源**：以 `master` 分支当前英文页为源；翻译时先把「原文锚点」更新为该页当前 hash
2. **不译项**：代码块、ini/参数名、路径、文件名、函数名、`FX` 等保留术语（见术语表）
3. **链接**：指向仓库/文件的链接一律保持指向上游 `ac-custom-shaders-patch`（保证长期有效）；用户反馈链接指向 AssettoCN 仓库
4. **结构**：标题层级（H1/H2/H3）、列表、表格、代码块与原文一一对应，不增删节
5. **术语**：严格按术语表；表外新术语首次出现时在 PR/issue 评论中提案补录

## 7. 术语表

### 7.1 前缀映射（文件名与标题）

| 英文前缀 | 中文 | 英文前缀 | 中文 |
| -- | -- | -- | -- |
| Cars | 车辆 | Tracks | 赛道 |
| General | 通用 | Post-processing | 后期处理 |
| Python Apps | Python 应用 | Misc | 杂项 |
| Other Things | 其他事项 | Unrelated | 无关 |
| Extra Lights | 额外灯光 | Mesh adjustment | 网格调整 |

### 7.2 保留不译

`FX`、`AO`/`VAO`、`CSP`、`KN5`、`ksAnim`、`COSMIC`、`LED`、`UV2`、`LUT`、`HDR`、`CUP`、`AI`、`Python`、`Lua`、`API`、`INI`、`ext_config` 等专有名/扩展名/参数名。

### 7.3 通用术语

| 英文 | 中文 | 英文 | 中文 |
| -- | -- | -- | -- |
| emissive | 自发光 | mesh | 网格 |
| shader | 着色器 | cubemap | 立方体贴图 |
| raycasting | 射线检测 | collider | 碰撞体 |
| suspension | 悬挂 | bonnet | 引擎盖 |
| wobbly | 晃动 | marbles | 胎屑 |
| flatspot | 平斑 | skidmarks | 刹车痕 |
| extended physics | 扩展物理 | setup | 设置 |
| config | 配置 | guessed config | 猜测配置 |
| emissive (灯) | 发光 | headlight | 大灯 |
| bounced light | 反射光 | dirt | 泥土 |

## 8. 工作流

1. Linear 领 issue（重译组 ASS-74~84）
2. `dev_cn` 分支翻译，逐页写 v1.0 元数据头
3. `python tools/wiki_l10n.py check` 通过（退出码 0）
4. 组内 checklist 全勾 → merge `dev_cn` → `mastercn`
5. `git push origincn mastercn`
6. Linear issue 置 Done + 实现评论

## 9. 旧格式（v0）迁移对照

| v0（废弃） | v1.0 |
| -- | -- |
| `> 原文标题：Cars – Lights`（标题式） | `> 原文页面：Cars-–-Lights` |
| `> 原文标题：Cars-–-Powertrain`（slug 式） | `> 原文页面：Cars-–-Powertrain` |
| `> 汉化更新时间：2026-01-14 13:17:13 +0800` | `> 汉化时间：2026-09-09T12:00:00+08:00` |
| `> 英文原文最新更新时间：2025-11-15 ...` | `> 原文锚点：<git hash>` |

v0 头在 108 页全量重译（ASS-74~84）中随译文一并替换；`wiki_l10n.py fix` 提供批量自动迁移。
