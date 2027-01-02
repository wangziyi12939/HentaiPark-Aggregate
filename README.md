# HentaiPark Aggregate

非官方第三方站点索引。仅供达到所在地法定年龄的用户使用。默认订阅收录 21 个第三方站点。从 678 条索引逐项抽测后，结合中文支持、资源类型与代理网络体验选出。未单独收录小说或音声插件。综合站内部可能仍有其他栏目。站点可能重复、失效或需要登录。插件由各上游作者维护，本站不托管插件脚本。

## 多语言完整版

[complete.json](https://raw.githubusercontent.com/wangziyi12939/HentaiPark-Aggregate/main/complete.json) 收录 137 个第三方插件。独立于默认精选和原始全量快照。支持各语种，排除小说、音声和游戏。不同版本有交集，按需选用。

从 678 项原始库中选出 324 个候选复测，102 个换样本再测。页面响应中位数上限为 3 秒，资源量参考列表链接、章节入口和图片元素数。视频抽查连续分段和首帧解码，图集抽查图片响应与尺寸。部分漫画只确认了目录和章节页。单一网络的抽样无法保证完整播放或阅读。此文件为独立快照，手动检查流程仍只检查默认精选。

## 默认精选

在「我的 → 站点 → ＋」粘贴以下地址，预览后勾选需要的站点并确认安装。

```text
https://raw.githubusercontent.com/wangziyi12939/HentaiPark-Aggregate/main/index.json
```

[8 项快照](https://raw.githubusercontent.com/wangziyi12939/HentaiPark-Aggregate/main/archive/selected-8.json) · [11 项快照](https://raw.githubusercontent.com/wangziyi12939/HentaiPark-Aggregate/main/archive/selected-11.json) · [精简版 5 项快照](https://raw.githubusercontent.com/wangziyi12939/HentaiPark-Aggregate/main/archive/selected-5.json) · [32 项快照](https://raw.githubusercontent.com/wangziyi12939/HentaiPark-Aggregate/main/archive/selected-32.json)

如需保留原来的 678 项，可使用[全量订阅](https://raw.githubusercontent.com/wangziyi12939/HentaiPark-Aggregate/main/full.json)。各版本有重叠，建议只选一个。

本次通过代理抽测公开页面、图片片段及连续视频分段，并对视频首段试解码。未在手机端完整播放、翻页或登录。官方内置来源不包含在索引中。

插件链接固定到上游提交，SHA-256 只校验内容一致性。安装前请自行检查代码和权限。

## 维护

在 Actions → Check upstream → Run workflow 手动检查。查看 compare 日志中的 changed（内容变化）、missing（文件缺失）和 failed（仓库检查失败）。全量版保留为初始快照。脚本只对比精选版现有路径与上游默认分支，无法发现新站点或移动后的文件。检查不会执行插件、提交改动或自动合并。

审核上游差异和版本声明后，通过独立分支同步 index.json 中的提交、哈希和元数据，运行 python check.py 检查结构并提交 PR。合并到 main 后订阅链接保持不变。需要回退时可撤销对应提交。
