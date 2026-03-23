@echo off
chcp 65001 >nul
echo ============================================================
echo     深度综合分析系统
echo ============================================================
echo.

echo [Step 1] 数据采集...
python deep_analysis.py
if %errorlevel% neq 0 (
    echo [错误] 数据采集失败
    pause
    exit /b 1
)

echo.
echo [Step 2] 生成报告...
python generate_report.py
if %errorlevel% neq 0 (
    echo [错误] 报告生成失败
    pause
    exit /b 1
)

echo.
echo ============================================================
echo [完成] 分析完成！
echo ============================================================
echo   - 数据文件: deep_analysis_data.json
echo   - 分析报告: deep_analysis_output.txt
echo   - 运行日志: data_collection.log
echo.
echo 即将打开分析报告...
timeout /t 2 /nobreak >nul

start notepad deep_analysis_output.txt

echo.
echo 按任意键退出...
pause >nul
