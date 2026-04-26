# DaviRain Su — 个人简历网站

## 预览

直接打开 `index.html` 在浏览器中即可查看。

```bash
open index.html
```

或者用 Python 启动一个本地服务器：

```bash
python3 -m http.server 8080
# 然后访问 http://localhost:8080
```

## 部署到 GitHub Pages

```bash
# 创建 gh-pages 分支（如果还没有）
git checkout --orphan gh-pages
git reset --hard
# 把 index.html 复制过来
cp /path/to/index.html .
git add index.html
git commit -m "deploy resume site"
git push origin gh-pages
```

然后在 GitHub 仓库 Settings > Pages 中选择 `gh-pages` 分支即可。

或者如果要部署到个人站点：

```bash
# 直接用 rsync/scp 上传到服务器
rsync -avz index.html user@your-server:/var/www/resume/
```
