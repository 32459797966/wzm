# 三秒抢空之后，夜校还有多远？

一篇关于上海青年夜校的数据新闻报道，做成可翻页的纸感网页：7 个书页、7 组交互式图表、5 幅原创矢量插画，配 48 秒原创背景音乐。

打开 `index.html` 即可阅读，或者部署到 GitHub Pages 用网址分享。

## 部署到 GitHub Pages（无需命令行）

1. 在 GitHub 新建一个 **Public** 仓库，例如 `shanghai-night-school`。
2. 点 **Add file → Upload files**，把本文件夹里的 `index.html` 和 `.nojekyll` 拖进去，Commit changes。
3. 进入仓库 **Settings → Pages**，Source 选择 **Deploy from a branch**，Branch 选 `main`、目录 `/ (root)`，Save。
4. 等一两分钟，Pages 顶部会显示网址，形如 `https://你的用户名.github.io/shanghai-night-school/`。

`.nojekyll` 是空文件，作用是让 GitHub 原样提供文件，不要用它自己的模板处理。

## 目录结构

```
index.html        最终页面：样式、脚本、图片、音乐全部内联，单个文件即可发布
build.py          从 src/ 重新生成 index.html
src/page.html     页面结构与正文（含 {{CSS}} {{JS}} {{AUDIO}} 占位符）
src/page.css      全部样式
src/page.js       翻页、图表、音乐等交互
src/figures.py    五幅矢量插画的生成代码
src/music.py      背景音乐的合成代码，输出 src/music.wav
src/music.wav     48 秒配乐，已被内联进 index.html
```

## 改了正文或样式之后

```bash
pip install beautifulsoup4 numpy scipy
python3 build.py          # 重新生成 index.html，当前代码与已交付版本逐字节一致
python3 src/music.py      # 只有想重新生成音乐时才需要
```

`index.html` 完全自包含：不加载任何外部字体、脚本或图片，所以既能双击本地打开，也能直接放到任意静态托管。

## 关于内容

报道中的数字来自小组整理的课程记录、教学点空间分析和公开社交平台文本；人物引语为公开表达的原话节选，不含采访。图表旁的「i」按钮里写有每张图的口径与限制。正式全网公开前，请自行确认数据、引语与图片的使用授权。
