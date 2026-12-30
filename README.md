# HentaiPark Aggregate

非官方第三方站点索引。仅供达到所在地法定年龄的用户使用。默认订阅精选 32 个站点，覆盖漫画 11、图集 10、动画 2、其他视频 9。未收录小说和音声。站点可能重复、失效或需要登录。插件由各上游作者维护，本站不托管插件脚本。

在「我的 → 站点 → ＋」粘贴以下地址，预览后勾选需要的站点并确认安装。

```text
https://raw.githubusercontent.com/wangziyi12939/HentaiPark-Aggregate/main/index.json
```

如需保留原来的 678 项，可使用[全量订阅](https://raw.githubusercontent.com/wangziyi12939/HentaiPark-Aggregate/main/full.json)。两个订阅有重叠，建议二选一。

精选版依据公开列表、单个内容页面的匿名访问和插件哈希检查筛选。未验证播放、完整阅读、登录或各地区网络可用性。

每个 url 指向上游具体提交，sha256 用于核对文件内容。哈希一致无法保证代码安全，请自行审查来源和权限。上游删除文件或仓库可能导致下载失败。

## 维护

在 Actions → Check upstream → Run workflow 手动检查。查看 compare 日志中的 changed（内容变化）、missing（文件缺失）和 failed（仓库检查失败）。全量版保留为初始快照。脚本只对比精选版现有路径与上游默认分支，无法发现新站点或移动后的文件。检查不会执行插件、提交改动或自动合并。

审核上游差异和版本声明后，通过独立分支同步 index.json 中的提交、哈希和元数据，运行 python check.py 检查结构并提交 PR。合并到 main 后订阅链接保持不变。需要回退时可撤销对应提交。
