# 成长日记 · 大班版（PWA）

给幼儿园大班（5–6 岁）小朋友的每日打卡工作台：识字、绘本、口算、英语磨耳朵、运动护眼、生活自理，打卡换星星和口粮，口粮喂宠物进化，星星换奖励，另有成就墙与家长中心。

## 在线地址

https://ieanson.github.io/growth-diary/

## 装到手机主屏

- iPhone：Safari 打开上面的地址 → 分享 → 添加到主屏幕
- Android：Chrome 打开 → 右上角菜单 → 「安装应用」或「添加到主屏幕」

安装后是独立窗口打开，断网也能用（页面与图标已缓存）。

## 数据

所有数据（任务、打卡、宠物、奖励、字卡进度）存在浏览器 localStorage，不上传任何服务器。
- 换设备 / 清缓存前，先在「成长仪表盘」导出备份（JSON），到新设备再导入。
- 家长密码默认 `1234`，在「设置」里改。

## 目录

- `index.html`：页面本体。首次构建时由发布快照生成并回写仓库；之后每次提交都直接用仓库内这份。
- `manifest.webmanifest` / `sw.js` / `icon.svg`：安装与离线缓存。
- `.github/workflows/deploy.yml`：构建（生成 192/512/180 图标）并部署到 GitHub Pages。
- `scripts/bootstrap.py`：给页面注入 manifest 与 Service Worker 注册。

## 重新构建

推送任意改动到 `main` 即在 Actions 里自动重建并部署；也可以在 Actions 页手动 Run workflow。
