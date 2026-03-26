@echo off
git add .
git commit -m "chore: push main files"
git branch -M main
git remote remove origin
git remote add origin https://github.com/AzamAbbasi123889/kafka-fraud-detection-real-time-banking.git
git push origin main
