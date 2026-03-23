@echo off
chcp 65001 >nul
echo ============================================================
echo     GitHub发布工具
echo ============================================================
echo.

echo [Step 1] 检查GitHub登录状态...
gh auth status
if %errorlevel% neq 0 (
    echo.
    echo ============================================================
    echo [错误] 未登录GitHub
    echo ============================================================
    echo 请先运行以下命令登录：
    echo.
    echo   gh auth login
    echo.
    echo 然后重新运行此脚本
    pause
    exit /b 1
)

echo.
echo [Step 2] 初始化Git仓库...
cd github-release
if exist .git (
    echo Git仓库已存在
) else (
    git init
    echo Git仓库初始化完成
)

echo.
echo [Step 3] 创建.gitignore...
copy .gitignore ..\.gitignore >nul 2>&1

echo.
echo [Step 4] 添加所有文件...
git add .

echo.
echo [Step 5] 提交更改...
git commit -m "Initial release v1.0.0 - Stock Portfolio Analysis Skill"

echo.
echo ============================================================
echo [Step 6] 创建GitHub仓库
echo ============================================================
echo.
set /p REPO_NAME="请输入仓库名称（例如：stock-portfolio-analysis）: "
if "%REPO_NAME%"=="" (
    set REPO_NAME=stock-portfolio-analysis
)
echo 仓库名称: %REPO_NAME%
echo.
set /p REPO_DESC="请输入仓库描述（可选，按Enter跳过）: "
echo.

echo 创建私有仓库还是公开仓库？
echo [1] 公开 (Public)
echo [2] 私有 (Private)
set /p VISIBILITY="请选择（默认公开）: "
if "%VISIBILITY%"=="2" (
    set VISIBILITY_FLAG=--private
) else (
    set VISIBILITY_FLAG=--public
)

echo.
echo 正在创建仓库...
gh repo create %REPO_NAME% %VISIBILITY_FLAG% --description "%REPO_DESC%" --source=.
if %errorlevel% neq 0 (
    echo.
    echo [警告] 仓库创建可能失败，尝试手动推送
    echo.
)

echo.
echo [Step 7] 推送到GitHub...
git remote add origin https://github.com/$(gh auth user)/%REPO_NAME%.git 2>nul
git branch -M main
git push -u origin main

if %errorlevel% neq 0 (
    echo.
    echo ============================================================
    echo [错误] 推送失败
    echo ============================================================
    echo 可能的原因：
    echo 1. 仓库名称已存在
    echo 2. 网络连接问题
    echo 3. 权限不足
    echo.
    echo 请检查后重试
    pause
    exit /b 1
)

echo.
echo ============================================================
echo [成功] 发布完成！
echo ============================================================
echo.
echo 📦 仓库地址:
echo   https://github.com/$(gh auth user)/%REPO_NAME%
echo.
echo 📤 分享链接:
echo   https://github.com/$(gh auth user)/%REPO_NAME%/archive/refs/heads/main.zip
echo.
echo 🎯 后续更新:
echo   1. 修改文件
echo   2. git add .
echo   3. git commit -m "更新说明"
echo   4. git push
echo.
echo 按任意键打开仓库页面...
pause >nul
start https://github.com/$(gh auth user)/%REPO_NAME%
