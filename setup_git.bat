@echo off
echo Happy to help you upload! Configuring Git...

REM 1. Set a default identity for this project so 'git commit' works
git config user.email "ruc_analysis@example.com"
git config user.name "RUC Analysis User"

REM 2. Initialize repository
git init

REM 3. Add all files
git add .

REM 4. Commit changes
git commit -m "Update: RUC Faculty Analysis Data and Charts"

REM 5. Prompt for URL
set /p remote_url="Enter your GitHub repository URL (e.g., https://github.com/fangzhaofeibi/rucprof.git): "

REM 6. Remove existing origin to prevent conflicts
git remote remove origin 2>nul

REM 7. Add the new remote
git remote add origin %remote_url%

REM 8. Ensure main branch and push
git branch -M main
echo Pushing to GitHub...
git push -u origin main

echo Done!
pause
