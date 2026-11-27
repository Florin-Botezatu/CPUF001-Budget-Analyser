@echo off
REM ==========================================================
REM Script Name: run_analyser.bat
REM Description: Runs the Budget Analyser executable from CLI
REM ==========================================================

echo Starting Personal Budget and Expense Analyser...

REM Check if the input data file exists before running
if not exist "expenses.txt" (
    echo Error: expenses.txt not found in the current directory!
    pause
    exit /b 1
)

REM Execute the compiled Python program passing expenses.txt as an argument
budget_analyser.exe expenses.txt

REM Display the generated report directly in the terminal
echo.
type budget_summary.txt
echo.

pause