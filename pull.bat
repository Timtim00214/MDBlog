@echo off
:: 防止乱码
chcp 65001 >nul

echo [Info] 开始拉取更新...


:: 从 Gitee 拉取
echo [1/1] 从 Gitee 拉取（如有冲突会以远程仓库为准！）...
git pull gitee master

echo.
echo [Success] 拉取完成。
pause