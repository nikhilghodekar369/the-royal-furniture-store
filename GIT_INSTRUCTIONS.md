Quick Git setup

To initialize a new repository locally and push to GitHub (replace the remote URL with your repo):

```sh
echo "# the-royal-furniture-store" >> README.md
git init
git add .
git commit -m "first commit"
git branch -M main
git remote add origin https://github.com/nikhilghodekar369/the-royal-furniture-store.git
git push -u origin main
```

Or, to push to an existing remote:

```sh
git remote add origin https://github.com/nikhilghodekar369/the-royal-furniture-store.git
git branch -M main
git push -u origin main
```

If you encounter authentication issues, create a GitHub Personal Access Token and use it as your password, or configure SSH keys.

Notes

- I removed a few global CSS selectors in `styles.css` to address linter warnings; the visual layout is preserved.
- If push fails due to authentication, follow GitHub docs to set up PATs or SSH keys.
