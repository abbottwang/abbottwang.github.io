# 汪宇的网页

线上地址：https://abbottwang.github.io/

包含两个页面：

- `resume/` — 个人简历。内容在 `resume/resume.md`，由 `resume/build.py` 生成静态页。
- `macbook-lost-found/` — MacBook 招领信息页，内容在 `macbook-lost-found/index.html`。
- 根目录 `index.html` 是两个页面的导航入口。

## 如何更新

修改对应文件后提交并推送：

```bash
git add -A && git commit -m "update website" && git push
```

GitHub Actions 会自动运行 `resume/build.py` 并把三个页面组装部署到 GitHub Pages。

## 本地预览

```bash
pip install markdown
python resume/build.py
open resume/_site/index.html     # 简历
open macbook-lost-found/index.html  # 招领页
```
