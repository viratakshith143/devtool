# Git and GitHub workflow

## Configure Git
```bash
git config --global user.name "G V Akshith"
git config --global user.email "YOUR_GITHUB_EMAIL"
```

## Initialize and commit
Run from the portfolio directory:
```bash
git init
git add .
git status
git commit -m "Create portfolio structure and homepage"
```

## Make logical commits
```bash
git add projects/python
git commit -m "Add Python practice projects"
git add projects/web
git commit -m "Add HTML and CSS website demos"
git add projects/ai docs README.md
git commit -m "Add AI disclosure and project documentation"
```

## Feature branch example
```bash
git switch -c feature/add-screenshots
# Add your own tested screenshots
git add .
git commit -m "Add project screenshots"
git switch main
git merge feature/add-screenshots
```

## Push to GitHub
Create an empty GitHub repository, then replace `YOUR-USERNAME`:
```bash
git remote add origin https://github.com/YOUR-USERNAME/Akshith-Portfolio.git
git branch -M main
git push -u origin main
```

For later updates:
```bash
git add .
git commit -m "Update portfolio content"
git push
```

## Inspect
```bash
git status
git log --oneline
git remote -v
```

Never commit passwords, API keys, access tokens or private files. Review `git status` before committing.
