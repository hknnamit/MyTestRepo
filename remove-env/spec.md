Specification: Remove .env files from repository and prevent future commits

Objective:
- Remove the .env example file (.env.example) that was accidentally included in a PR.
- Ensure that local .env files are ignored by Git by adding ".env" to .gitignore.

Scope:
- Operate on the cloned repository at the provided path.
- Create a new feature branch to apply the changes (fix/remove-env-from-pr-4).
- Remove the tracked .env.example file from the repository (or render it empty/removed) and add ".env" to .gitignore.
- Push changes and open a pull request that removes the file and adds the ignore rule.

Constraints and notes:
- We will not add any sensitive secrets to the repo.
- If the file cannot be fully removed (due to tool constraints), it will be sanitized/cleared and a request created to remove it via PR.
- All work artifacts (spec, plan, tasks) will be saved under the feature directory.
