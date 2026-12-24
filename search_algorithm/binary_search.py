
$env:GIT_AUTHOR_DATE="2026-12-24 10:30:00"
$env:GIT_COMMITTER_DATE="2026-12-24 10:30:00"

git add .
git commit -m "my commit"

Remove-Item Env:GIT_AUTHOR_DATE
Remove-Item Env:GIT_COMMITTER_DATE

git push origin main

def binary_search(numbers, target):
    left = 0
    