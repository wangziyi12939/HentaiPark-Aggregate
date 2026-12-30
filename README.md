# HentaiPark Aggregate

非官方第三方站点索引。仅供达到所在地法定年龄的用户使用。默认订阅收录 11 个第三方站点。漫画为动漫屋、腐漫画、极速漫画，图集为次元宝箱、91图图、Cos波蕾、XXCosplay、30Galleries，视频为夜社、AVBEBE、Xstream。未单独收录小说或音声插件。综合站内部可能仍有其他栏目。站点可能重复、失效或需要登录。插件由各上游作者维护，本站不托管插件脚本。

在「我的 → 站点 → ＋」粘贴以下地址，预览后勾选需要的站点并确认安装。

```text
https://raw.githubusercontent.com/wangziyi12939/HentaiPark-Aggregate/main/index.json
```

[精简版 5 项快照](https://raw.githubusercontent.com/wangziyi12939/HentaiPark-Aggregate/main/archive/selected-5.json) · [32 项快照](https://raw.githubusercontent.com/wangziyi12939/HentaiPark-Aggregate/main/archive/selected-32.json)

如需保留原来的 678 项，可使用[全量订阅](https://raw.githubusercontent.com/wangziyi12939/HentaiPark-Aggregate/main/full.json)。各版本有重叠，建议只选一个。

精选版按单一网络的匿名抽样筛选。漫画检查目录、章节页和图片样本，未确认完整翻页。图集抽测正文图片，视频抽测公开媒体片段，AVBEBE 和 Xstream 仅部分链接通过，无法保证正片播放或所有线路均可用。未验证播放、完整阅读、登录或各地区网络可用性。

每个 url 指向上游具体提交，sha256 用于核对文件内容。哈希一致无法保证代码安全，请自行审查来源和权限。上游删除文件或仓库可能导致下载失败。

## 维护

在 Actions → Check upstream → Run workflow 手动检查。查看 compare 日志中的 changed（内容变化）、missing（文件缺失）和 failed（仓库检查失败）。全量版保留为初始快照。脚本只对比精选版现有路径与上游默认分支，无法发现新站点或移动后的文件。检查不会执行插件、提交改动或自动合并。

审核上游差异和版本声明后，通过独立分支同步 index.json 中的提交、哈希和元数据，运行 python check.py 检查结构并提交 PR。合并到 main 后订阅链接保持不变。需要回退时可撤销对应提交。
