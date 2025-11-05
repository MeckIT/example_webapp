# 🧭 Git Naming Best Practices

A short and actionable guide for consistent **branch** and **commit** naming conventions.

---

## 🌿 Branch Naming

**Format:**  
<type>/<short-description>


| Type | Description | Example |
|------|--------------|----------|
| `feature/` | New feature or enhancement | `feature/add-login-page` |
| `bugfix/` | Fix for a known bug | `bugfix/fix-user-auth` |
| `hotfix/` | Urgent fix in production | `hotfix/update-env-config` |
| `chore/` | Maintenance, tooling, dependencies | `chore/update-dependencies` |
| `docs/` | Documentation changes | `docs/improve-readme` |
| `refactor/` | Code refactoring (no behavior change) | `refactor/cleanup-api-service` |
| `test/` | Adding or improving tests | `test/add-login-tests` |

**Guidelines:**
- Use **lowercase** and **hyphens (`-`)** for readability.  
- Be **short but descriptive**.  
- Avoid special characters or spaces.  
- Keep naming consistent across the team.  

✅ **Good:** `feature/add-user-profile`  
❌ **Bad:** `NewFeature_UserProfile` or `fix bug in login`

---

## 💬 Commit Message Naming

**Format:**  
<type>(optional-scope): short description


### 🔹 Examples

| Type | Purpose | Example |
|------|----------|----------|
| `feat` | New feature | `feat(auth): add JWT authentication` |
| `fix` | Bug fix | `fix(ui): correct button alignment on mobile` |
| `docs` | Documentation update | `docs: update installation instructions` |
| `refactor` | Code refactor (no new feature or fix) | `refactor(api): simplify data mapping` |
| `test` | Add or update tests | `test(user): add unit tests for login` |
| `chore` | Maintenance, tooling, config | `chore: update dependencies` |
| `style` | Code style or formatting | `style: fix linting warnings` |
| `perf` | Performance improvements | `perf(api): improve query speed` |

---

### 🧱 Guidelines
- Follow the [**Conventional Commits**](https://www.conventionalcommits.org/en/v1.0.0/) standard.  
- Start the message with a **lowercase verb**.  
- Keep the title **under 72 characters**.  
- Add a **body** if you need to explain *why* or *how*.  
- Use `"BREAKING CHANGE:"` in the body when applicable.  
- Reference related issues:  
  - `fix: handle null value (#42)`  

---

## ✅ Quick Summary

| Concept | Tip |
|----------|-----|
| **Branches** | Describe *what* you’re doing (`feature/add-login`) |
| **Commits** | Describe *why/what* you changed (`fix(api): prevent null crash`) |
| **Consistency** | Use the same structure for all contributors |
| **Traceability** | Link commits to GitHub issues when possible |

---

💡 **Pro tip:**  
Use short, frequent commits — each should represent one logical change.  
Example:  
feat(profile): add avatar upload
fix(profile): handle missing avatar image
docs(profile): update user profile README