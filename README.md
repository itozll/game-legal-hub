# Game Legal Hub

游戏隐私政策和服务条款的独立 Git 仓库。项目根以项目设置为准，各功能子目录独立管理；默认只读取当前项目设置目录。ring-titan 是游戏仓库，game-legal-hub 是协议仓库。

```text
game-legal-hub/
├── docs/
│   ├── .nojekyll            # 禁用 Jekyll，保留静态网页
│   ├── index.html           # 协议中心入口
│   ├── ring-titan/
│   │   ├── zh-CN/
│   │   │   ├── privacy-policy.md
│   │   │   └── terms-of-service.md
│   │   ├── en/
│   │   │   ├── privacy-policy.md
│   │   │   └── terms-of-service.md
│   │   └── README.md
│   └── meowdoku/
│       ├── zh-CN/privacy-policy.md
│       ├── zh-CN/terms-of-service.md
│       ├── en/privacy-policy.md
│       ├── en/terms-of-service.md
│       ├── zh-Hans/privacy-policy.md
│       ├── zh-Hans/terms-of-service.md
│       ├── zh-Hant/privacy-policy.md
│       ├── zh-Hant/terms-of-service.md
│       ├── ja/privacy-policy.md
│       ├── ja/terms-of-service.md
│       ├── ko/privacy-policy.md
│       ├── ko/terms-of-service.md
│       ├── es/privacy-policy.md
│       ├── es/terms-of-service.md
│       ├── pt/privacy-policy.md
│       ├── pt/terms-of-service.md
│       ├── ru/privacy-policy.md
│       ├── privacy/          # 原始多语言网页与资产
│       ├── index.html        # 保留语言入口
│       └── README.md
├── templates/               # zh-CN、en 共用协议模板
├── tools/                   # 网页生成与校验
├── tests/                   # 协议入口语言路由
├── references/meowdoku/     # 原始模板与迁移校验清单（非发布内容）
├── registry.json
├── AGENTS.md
└── README.md
```

## 当前内容

| 游戏 | 语言 | 隐私政策 | 服务条款 |
| --- | --- | --- | --- |
| Meow Garden（meowdoku） | en、zh-CN/zh-Hans、zh-Hant、ja、ko、es、pt、ru | 原文迁入，生效日期 2026-10-07；俄语译文更新于 2026-10-14 | 原七种语言及简体别名：1.0.0-draft，未生效；俄语 missing |
| Ring Titan | zh-CN、en、es、ru | 1.0.0-draft，未生效 | 中英：1.0.0-draft，未生效；西俄：missing |
| BlockPop / 方块泡泡 | zh-CN、en、ru、ar | 1.0.0-draft，未生效 | missing |

- [Ring Titan 中文隐私政策](docs/ring-titan/zh-CN/privacy-policy.md) / [English](docs/ring-titan/en/privacy-policy.md)
- [Ring Titan 中文服务条款](docs/ring-titan/zh-CN/terms-of-service.md) / [English](docs/ring-titan/en/terms-of-service.md)
- [Ring Titan 发布核对说明](docs/ring-titan/README.md)
- Meow Garden 服务条款草案：[简体中文](docs/meowdoku/zh-CN/terms-of-service.md) / [English](docs/meowdoku/en/terms-of-service.md) / [繁體中文](docs/meowdoku/zh-Hant/terms-of-service.md) / [日本語](docs/meowdoku/ja/terms-of-service.md) / [한국어](docs/meowdoku/ko/terms-of-service.md) / [Español](docs/meowdoku/es/terms-of-service.md) / [Português](docs/meowdoku/pt/terms-of-service.md) / [zh-Hans](docs/meowdoku/zh-Hans/terms-of-service.md)
- [Meow Garden 迁移说明](docs/meowdoku/README.md)

## 登记表规则

registry.json 的 schema_version 为 1。games 记录稳定游戏 id、展示名称、来源版本及 locales；每种语言有 privacy-policy、terms-of-service 两项，记录 status、version、updated_date、effective_date 和相对 path。

- published：登记表已有生效日期；Meow Garden 保留旧协议状态，不代表新站点已上线。
- draft：待发布草案，effective_date 必须为 null，不能作为已生效协议展示。
- missing：未提供该协议，路径、版本及日期均为 null。
- zh-Hans 是 Meow Garden 简体中文兼容别名；两份规范文本必须一致。
- 模板不登记为游戏协议，不可把占位符原样发布。

## 维护与验证

```sh
python -X utf8 tools/build-meowdoku-privacy.py
python -X utf8 tools/validate.py
node --test tests/meowdoku-privacy-entry.test.cjs
# 需要明确授权访问源仓库；使用迁移前 Git 快照核对已移除的正文与模板
python -X utf8 tools/validate.py --migration-source ../meowdoku-cocos
```

维护规范 Markdown 时同步 registry.json。Meow Garden 隐私网页及兼容 Markdown 由生成脚本统一生成，不再手工修改；原始模板与迁移清单位于 references/meowdoku/。校验工具检查登记数据、日期、链接及简体别名；迁移时额外使用 --migration-source 核对原文及模板字节一致性。清单保留初次迁移的原始摘要，后续协议修订需正常更新版本、日期和核验记录，不应把新版正文伪称为原文迁移。

发布 Ring Titan 前完成其发布核对说明，填入实际主体与联系方式、确认宿主与目标地区、更新生效日期并将中英文状态一起改为 published。

## 发布与旧链接

发布内容位于 docs/，其中 docs/.nojekyll 保留静态网页并禁用 Jekyll。GitHub Pages 设置选择 Deploy from a branch，分支 main，目录 /docs，点击 Save。发布根目录 docs 不出现在 URL 中，也没有 games 路径段。

发布入口：

- 协议中心：https://itozll.github.io/game-legal-hub/
- Meow Garden：https://itozll.github.io/game-legal-hub/meowdoku/
- 英文隐私网页：https://itozll.github.io/game-legal-hub/meowdoku/privacy/en.html

原 ?lang= 和 ?select=1 行为仍保留。Ring Titan 已提供由 Markdown 草案生成的中英文 HTML 阅读页，入口为 https://itozll.github.io/game-legal-hub/ring-titan/ 。草案状态和日期保留在登记表中；修改规范文本时须同步对应 HTML。隐私政策阅读页及 Markdown 仅显示本语言标题和正文，不添加其他语言链接、导航、品牌页脚、发布说明、状态、版本、更新日期或生效日期。语言选择放在独立入口页。所有修改在 main 上验证后直接提交。

旧 https://itozll.github.io/meowdoku-legal/ 及 /privacy/ 链接保留；未删除旧仓库、未修改旧站点或游戏内协议链接。新站点确认可访问后再单独切换入口。

Ring Titan 西班牙语与俄语隐私协议译文（2026-10-20，草案）：[Español](docs/ring-titan/es/privacy-policy.html) / [Русский](docs/ring-titan/ru/privacy-policy.html)。

BlockPop 四语隐私草案与发布核对说明：[阅读入口](docs/blockpop/index.html) / [核对说明](docs/blockpop/README.md)。正文修改后运行 python tools/build-blockpop-privacy.py，同步生成 HTML；--check 仅校验一致性。
