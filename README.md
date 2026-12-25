# LoonLab

轻量、可独立安装的 Loon 插件实验室。优先保持 App 的正常功能，使用精确匹配、最小解密范围和合成数据回归测试。

## 插件目录

| 插件 | 说明 | 安装 |
|---|---|---|
| 酷安开屏修复（精简版） | 精确拦截 Tanx 配置请求，过滤开屏广告配置，保留数码、手机等频道的数据接口。 | [安装稳定版](https://www.nsloon.com/openloon/import?plugin=https%3A%2F%2Fraw.githubusercontent.com%2FAMAOA%2Floon-lab%2Fmain%2Fplugins%2FCoolApk-Splash-Fix.lpx) · [固定 v0.1.0](https://raw.githubusercontent.com/AMAOA/loon-lab/v0.1.0/plugins/CoolApk-Splash-Fix.lpx) · [源码](plugins/CoolApk-Splash-Fix.lpx) |
| 闲鱼 HTTPDNS 兼容补丁 | 针对闲鱼客户端的特定 HTTPDNS 分发路径，配合现有闲鱼去广告插件恢复识别；并非独立完整去广告插件。 | [安装稳定版](https://www.nsloon.com/openloon/import?plugin=https%3A%2F%2Fraw.githubusercontent.com%2FAMAOA%2Floon-lab%2Fmain%2Fplugins%2FXianyu-HTTPDNS-Fix.lpx) · [固定 v0.2.0](https://raw.githubusercontent.com/AMAOA/loon-lab/v0.2.0/plugins/Xianyu-HTTPDNS-Fix.lpx) · [源码](plugins/Xianyu-HTTPDNS-Fix.lpx) |

安装后开启所需的 MITM 和 Rewrite；请先禁用功能重叠的旧酷安插件，避免多个改写同时生效。该插件不包含通用信息流广告过滤；不保证所有版本、所有广告来源有效。Tanx 配置接口是共享广告 SDK 接口，可能影响使用该接口的其他 App。可单独关闭本插件回退。


闲鱼补丁需要 [可莉的闲鱼去广告](https://kelee.one/Tool/Loon/Lpx/FleaMarket_remove_ads.lpx) 及 [可莉、VirgilClyne 的 HTTPDNS 拦截器](https://kelee.one/Tool/Loon/Lpx/Block_HTTPDNS.lpx) 保持启用。它不包含第三方插件的代码，不改写登录、交易、订单、聊天、隐私或权限接口。由于阻断 HTTPDNS 分发可能产生 SDK 重试或增加延迟、耗电，遇到连接异常请先关闭此补丁回退。已在闲鱼 iOS 7.29.70 真机确认「我的」接口重新命中既有过滤，用户报告推荐卡片正常过滤；未对全部业务场景做验证。

## 来源与致谢

感谢可莉、RuCu6、VirgilClyne 等上游插件作者。我们的插件均基于独立诊断编写；闲鱼补丁依赖既有社区插件执行实际内容过滤。详见 [ATTRIBUTIONS.md](ATTRIBUTIONS.md)，其中区分参考、运行依赖和代码复用，列出官方来源。

## 结构

- `plugins/`：每个 App 一个独立 .lpx，按需安装、启用和更新。
- `scripts/`：仅在声明式 Rewrite 不适用时加入经过审查的脚本。
- `tests/`：完全合成的测试数据与回归测试；不存储真实抓包。
- `catalog.json`：插件 ID、名称、版本及独立下载链接。
- `CHANGELOG.md`：版本变更记录。

## 开发与发布

main = 稳定版；dev = 开发实验。每次修改通过 PR 和 CI，再合入 main。稳定版本可由 Git Tag 固定下载；用版本发布说明记录兼容性和回滚路径。

本地回归：需要 Python 3.10+ 和 jq 1.8+（PATH 可用，或设置 `JQ_BIN`）。

```sh
python -m unittest discover -s tests -v
```

CI 运行相同的测试，检查目录、精确匹配和实际 jq 表达式。它不是 Loon 真机测试的替代品；发布前仍需在 Loon 真机中校验语法以及冷启动、普通页面、禁用回滚。

本项目独立维护，与 Loon、酷安和广告 SDK 厂商无关联。只发布自编写插件和合成测试数据，不收集任何账户、设备标识、真实流量、证书、代理节点或订阅配置。

[官方插件文档](https://nsloon.app/docs/Plugin/) · [Rewrite 文档](https://nsloon.app/docs/Rewrite/rewrite_v2/) · [URL Scheme](https://nsloon.app/docs/Scheme/)
