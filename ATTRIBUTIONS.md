# 来源与致谢 / Attributions

感谢为 Loon 社区持续维护插件、工具和文档的作者。LoonLab 是独立维护的补丁仓库，不代表或重新发布上游项目。

## 第三方插件

| 插件 | 作者（[可莉插件中心](https://hub.kelee.one/) 标注） | 原始来源 | 与 LoonLab 的关系 |
|---|---|---|---|
| 酷安去广告 | RuCu6、可莉 | [CoolApk_remove_ads.lpx](https://kelee.one/Tool/Loon/Lpx/CoolApk_remove_ads.lpx) | 原有插件作为故障定位和行为对照；新版由我们根据实际请求独立编写，不是移植，也不需要安装原插件。 |
| 闲鱼去广告 | 可莉 | [FleaMarket_remove_ads.lpx](https://kelee.one/Tool/Loon/Lpx/FleaMarket_remove_ads.lpx) | 运行依赖；其原始改写实现负责广告内容过滤。LoonLab 只增加 HTTPDNS 兼容规则，不能单独替代上游。 |
| HTTPDNS 拦截器 | 可莉、VirgilClyne | [Block_HTTPDNS.lpx](https://kelee.one/Tool/Loon/Lpx/Block_HTTPDNS.lpx) | 真机验证时共同启用的运行依赖；负责已有 HTTPDNS 规则，LoonLab 补丁只覆盖独立观察到的新增范围。 |

这些第三方插件应直接从作者的原始来源安装，授权与使用条件以各自作者为准。LoonLab 未复制、移植、打包或再分发上游插件正文和脚本。没有把公开可访问的第三方源代码视为自动获得再分发许可。

## 文档与测试工具

- [Loon 官方插件规范](https://nsloon.app/docs/Plugin/) 和 [Rewrite 规范](https://nsloon.app/docs/Rewrite/rewrite_v2/)：配置写法及接口设计参考。
- [Loon 官方规则文档](https://nsloon.app/docs/Rule/)：规则匹配逻辑参考。
- [jq](https://github.com/jqlang/jq)、[Python](https://www.python.org/) 和 [GitHub Actions checkout](https://github.com/actions/checkout)：本地及 CI 回归测试工具，未将其二进制或源代码纳入本仓库。

## 维护约定

发布每个新插件前记录原作者、原始链接、参考/依赖/复用类型；如果实际复制或改编第三方代码，必须首先确认许可并保留要求的版权、许可及署名。不能确认许可时不转载，优先独立实现或链接原来源。公开可浏览不等于已授权复用。

本仓库的测试样例为合成数据，不保存真实 HTTP 记录、账号、设备标识或私有配置。
