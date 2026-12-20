# 简历网站

线上地址：https://abbottwang.github.io/resume/

## 如何更新

1. 编辑 `resume.md`（顶部 `---` 之间是姓名、联系方式等基本信息，下面是正文各板块）。
2. 提交并推送到 GitHub：

   ```bash
   git add resume.md && git commit -m "update resume" && git push
   ```

3. GitHub Actions 会自动运行 `build.py` 重新生成网页并部署，约 1 分钟后刷新线上地址即可。

也可以在 GitHub 仓库页面直接点开 `resume.md`，用右上角铅笔图标在线编辑并提交。

## 本地预览

```bash
pip install markdown
python build.py
open _site/index.html
```
