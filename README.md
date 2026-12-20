# 汪宇的网页

线上地址：

- 个人主页：<https://abbottwang.github.io/personal-page/>
- 简历：<https://abbottwang.github.io/resume/>
- MacBook 招领：<https://abbottwang.github.io/macbook-lost-found/>

不发布根路径主页（`https://abbottwang.github.io/` 会返回 404），只部署上述三个子页面：

- `personal-page/` — 个人主页，简短介绍，模板内容在 `personal-page/index.html`。
- `resume/` — 个人简历。内容在 `resume/resume.md`，由 `resume/build.py` 生成静态页。
- `macbook-lost-found/` — MacBook 招领信息页，内容在 `macbook-lost-found/index.html`。

## 如何更新

修改对应文件后提交并推送：

```bash
git add -A && git commit -m "update website" && git push
```

GitHub Actions 会自动运行 `resume/build.py` 并把三个页面组装部署到 GitHub Pages。

## 本地预览

首次使用先创建虚拟环境并安装依赖（`requirements.txt`）：

```bash
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
```

之后每次预览：

```bash
python resume/build.py
open resume/_site/index.html     # 简历
open macbook-lost-found/index.html  # 招领页
```

`.venv/` 已被 `.gitignore` 忽略，不会提交到仓库。
