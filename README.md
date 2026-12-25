# Loyalsoldier 分流规则 · Loon 转换版

2026-12-12 · 本仓库收录域名直连规则、BL 规则和 Apple 合并规则，不是整份 Loon 配置。不包含节点、订阅密钥、DNS 设置、IP 规则或默认策略。

| 文件 | 用途 |
| --- | --- |
| `rules/direct-local.txt` | 本地规则，每条已带 `DIRECT`。合并到现有配置副本的 `[Rule]`，不要替换整份配置。 |
| `rules/direct.lsr` | 订阅用的规则正文，不含策略。存入私有仓库可以归档；若未来用可访问的规则地址订阅，在 `[Remote Rule]` 为该订阅选择 `DIRECT`。 |
| `source/direct.txt`、`scripts/convert_direct.py` | 原始快照及可复现转换脚本，运行时不依赖网络。 |
| `rules/BL.lsr` | 订阅用的 BL 规则正文，不含策略。在 `[Remote Rule]` 为该订阅选择代理策略。 |
| `source/gfw.txt`、`scripts/convert_bl.py` | 上游快照及可复现转换脚本，只写出 `rules/BL.lsr`，运行时不依赖网络。 |
| `LICENSE` | 上游 GPL v3 许可证原文。 |

## 直连规则首版核验

- 原有的 108,681 条逐项转换，保留顺序；其中 562 条精确匹配（`DOMAIN`），108,119 条带 `+.` 的后缀匹配（`DOMAIN-SUFFIX`）。无原始重复行、无丢弃项。
- 2026-12-13 按上游 release 分支更新：现为 108,645 条，保留顺序；其中 562 条精确匹配（`DOMAIN`），108,083 条带 `+.` 的后缀匹配（`DOMAIN-SUFFIX`）。与上一版相比，上游移除 37 条、新增 1 条，均为后缀匹配。无原始重复行、无丢弃项。
- 2026-12-14 按上游 release 分支更新：现为 108,607 条，保留顺序；其中 562 条精确匹配（`DOMAIN`），108,045 条带 `+.` 的后缀匹配（`DOMAIN-SUFFIX`）。与上一版相比，上游移除 39 条、新增 1 条，均为后缀匹配。无原始重复行、无丢弃项。
- 2026-12-16 按上游 release 分支更新：现为 108,563 条，保留顺序；其中 562 条精确匹配（`DOMAIN`），108,001 条带 `+.` 的后缀匹配（`DOMAIN-SUFFIX`）。与上一版相比，上游移除 51 条、新增 7 条，均为后缀匹配。无原始重复行、无丢弃项。
- 2026-12-17 按上游 release 分支更新：现为 108,652 条，保留顺序；其中 562 条精确匹配（`DOMAIN`），108,090 条带 `+.` 的后缀匹配（`DOMAIN-SUFFIX`）。与上一版相比，上游移除 68 条、新增 157 条，均为后缀匹配。无原始重复行、无丢弃项。
- 2026-12-21 按上游 release 分支更新：现为 108,202 条，保留顺序；其中 44 条精确匹配（`DOMAIN`），108,158 条带 `+.` 的后缀匹配（`DOMAIN-SUFFIX`）。与上一版相比，上游移除 763 条（536 条精确匹配、227 条后缀匹配）、新增 313 条（18 条精确匹配、295 条后缀匹配）。无原始重复行、无丢弃项。
- 2026-12-23 按上游 release 分支更新：现为 108,156 条，保留顺序；其中 44 条精确匹配（`DOMAIN`），108,112 条带 `+.` 的后缀匹配（`DOMAIN-SUFFIX`）。与上一版相比，上游移除 51 条、新增 5 条，均为后缀匹配。无原始重复行、无丢弃项。
- 2026-12-25 按上游 release 分支更新：现为 108,094 条，保留顺序；其中 44 条精确匹配（`DOMAIN`），108,050 条带 `+.` 的后缀匹配（`DOMAIN-SUFFIX`）。与上一版相比，上游移除 69 条、新增 7 条，均为后缀匹配。无原始重复行、无丢弃项。
- 源表含 49 个单标签后缀，包括 `+.cn`。这是宽泛的直连项，转换保留这个范围，不额外扩充。源表也有部分广告相关域名，不代表这些域名应覆盖你已有的拦截策略。
- 先备份并用 Loon 配置副本测试。在现有 `[Rule]` 中把需要保留的本地代理、拦截例外放在直连规则之前，保留原来的 `FINAL`。Loon 的本地规则优先于插件和订阅；如果现有例外只在插件或远程规则里，不要把整张表直接加进正在使用的配置。合并后用 Loon 请求记录确认典型域名的实际策略。
- 已做文件级逐行反向比对，未在你的 iPhone 上做运行验证。仓库公开时可使用 Raw 链接订阅；如改回私有，应改用本地版。不要把 GitHub 令牌放进配置或链接。

## 来源与复现

- [Loyalsoldier/clash-rules：当前快照 direct.txt](https://github.com/Loyalsoldier/clash-rules/blob/7c78f00d290014137c981593f9b02fd6fa64d42c/direct.txt)（release 分支提交 `7c78f00`，2026-12-25 更新；首版来自 `cfca662`）
- [上游许可证](https://github.com/Loyalsoldier/clash-rules/blob/master/LICENSE)
- [Clash 域名语义](https://wiki.metacubex.one/en/handbook/syntax/#domain-wildcards) · [Loon 域名规则](https://nsloon.app/docs/Rule/domain_rule/) · [Loon 优先级](https://nsloon.app/docs/Rule/)
- 源文件 SHA-256：`d35d24df5312bd7390976f4e63098ac1579366f722eb914cff41d33b85964829`
- 转换版本继续保留 GPL v3 许可和上游出处；格式转换未对规则数据作筛选或增删。

```sh
python3 scripts/convert_direct.py source/direct.txt rules
```

## Apple 合并规则

[`apple.lsr` 公开订阅链接](https://raw.githubusercontent.com/flashsina/LoonRules/main/rules/apple.lsr) · [`apple-local.txt` 本地直连版](rules/apple-local.txt)

在 Loon 中添加上面的 Raw 链接，策略选择 `DIRECT`。这是同一份规则的两种用法，不需要同时添加订阅和本地版。

首次转换将 Loyalsoldier 的 [icloud.txt](https://github.com/Loyalsoldier/clash-rules/blob/cfca662055d4d32e5ad04ab58b3a2dbf8df0828f/icloud.txt) 与 [apple.txt](https://github.com/Loyalsoldier/clash-rules/blob/cfca662055d4d32e5ad04ab58b3a2dbf8df0828f/apple.txt) 合成一份。两个段落保留来源标记：iCloud 53 条、Apple 162 条，共 215 条；Apple 组 3 条同策略子域已被更宽后缀覆盖，因此省去。原始快照和 GPL v3 许可保留。后续上游版本以更新提交记录为准。

```sh
python3 scripts/merge_apple.py source/icloud.txt source/apple.txt rules
```

## BL

[`BL.lsr` 公开订阅链接](https://raw.githubusercontent.com/flashsina/LoonRules/main/rules/BL.lsr)

BL 共 4493 条 `DOMAIN-SUFFIX`。订阅文件不含策略，在 Loon 里为该订阅选择代理策略。

上游来源：<https://raw.githubusercontent.com/Loyalsoldier/clash-rules/release/gfw.txt>

原始快照在 `source/gfw.txt`（SHA-256 `33f81d050a1d76f61ccdd36b59d1444e9d47250560f9ec6993af4b024816e170`）。转换保留顺序，未筛选或增删。

```sh
python3 scripts/convert_bl.py source/gfw.txt rules
```
