# HentaiPark Aggregate

非官方第三方站点索引。仅供达到所在地法定年龄的用户使用。初版收录 678 个站点 key，来自 23 个上游仓库。站点可能重复、失效或需要登录。插件由各上游作者维护，本站不托管插件脚本。

在「我的 → 站点 → ＋」粘贴以下地址，预览后勾选需要的站点并确认安装。

```text
https://raw.githubusercontent.com/wangziyi12939/HentaiPark-Aggregate/main/index.json
```

每个 url 指向上游具体提交，sha256 用于核对文件内容。哈希一致无法保证代码安全，请自行审查来源和权限。上游删除文件或仓库可能导致下载失败。

## 维护

在 Actions → Check upstream → Run workflow 手动检查。查看 compare 日志中的 changed（内容变化）、missing（文件缺失）和 failed（仓库检查失败）。脚本只对比现有路径与上游默认分支，无法发现新站点或移动后的文件。检查不会执行插件、提交改动或自动合并。

审核上游差异和版本声明后，通过独立分支同步 index.json 中的提交、哈希和元数据，运行 python check.py 检查结构并提交 PR。合并到 main 后订阅链接保持不变。需要回退时可撤销对应提交。
