# Task 3 — Merge Conflicts

## What This Task Is About

A merge conflict happens when two people change the exact same line
in the same file and Git cannot decide which version to keep.

Git does not crash. It does not delete anything. It just marks the
file and says "I found two versions of this line — you decide which one to keep."

This task shows you how to create a conflict, read the conflict markers,
and fix it.

---

## What a Conflict Looks Like Inside a File

When Git detects a conflict it adds markers to the affected file:

```
<<<<<<< HEAD
N_ESTIMATORS = 200
=======
N_ESTIMATORS = 150
>>>>>>> conflict-branch-b
```

- Everything between `<<<<<<< HEAD` and `=======` is YOUR version
- Everything between `=======` and `>>>>>>>` is the INCOMING version
- You need to delete all three marker lines and keep whichever value you want

---

## Your Task

You are going to create two branches that both change the same lines
in `config.py`. Then you will merge them and fix the conflict.

---

### Step 1 — Start from main

```bash
git checkout main
git pull
```

---

### Step 2 — Create branch A and change config.py

```bash
git checkout -b conflict-branch-a
```

Open `task3_merge_conflict/config.py` and change these two lines:

```python
N_ESTIMATORS = 200
MAX_DEPTH    = 8
```

Save the file. Commit:

```bash
git add task3_merge_conflict/config.py
git commit -m "conflict-branch-a: Increase estimators to 200 and depth to 8"
```

---

### Step 3 — Go back to main and create branch B

```bash
git checkout main
git checkout -b conflict-branch-b
```

Open `task3_merge_conflict/config.py` again. This time change these lines to DIFFERENT values:

```python
N_ESTIMATORS = 150
MAX_DEPTH    = 6
```

Save the file. Commit:

```bash
git add task3_merge_conflict/config.py
git commit -m "conflict-branch-b: Set estimators to 150 and depth to 6"
```

---

### Step 4 — Merge branch A first (this works)

```bash
git checkout main
git merge conflict-branch-a
```

This merges cleanly. Main now has the branch A values.

---

### Step 5 — Try to merge branch B (this creates the conflict)

```bash
git merge conflict-branch-b
```

You will see:

```
CONFLICT (content): Merge conflict in task3_merge_conflict/config.py
Automatic merge failed; fix conflicts and then commit the result.
```

Do not panic. This is expected.

---

### Step 6 — See what Git is telling you

```bash
git status
```

You will see `config.py` listed under "Unmerged paths".

---

### Step 7 — Open the file and fix it

```bash
code task3_merge_conflict/config.py
```

You will see the conflict markers inside the file. It looks something like:

```python
<<<<<<< HEAD
N_ESTIMATORS = 200
MAX_DEPTH    = 8
=======
N_ESTIMATORS = 150
MAX_DEPTH    = 6
>>>>>>> conflict-branch-b
```

Decide what you want. For example keep 200 estimators but use depth 7 as a compromise:

```python
N_ESTIMATORS = 200
MAX_DEPTH    = 7
```

Delete ALL three marker lines (`<<<<<<<`, `=======`, `>>>>>>>`).
Save the file.

Before moving on, double check there are no conflict markers left.
Open the file and do a visual scan or search for `<<<<` in VS Code.

---

### Step 8 — Mark the conflict as resolved

```bash
git add task3_merge_conflict/config.py
git status
```

Status should now say "All conflicts fixed but you are still merging."

---

### Step 9 — Complete the merge

```bash
git commit -m "Resolve merge conflict in config.py — 200 estimators, depth 7"
```

---

### Step 10 — Push and clean up

```bash
git push
git branch -d conflict-branch-a
git branch -d conflict-branch-b
```

---

## The Most Important Thing to Remember

A conflict is not an error. Git is not broken. Your code is not broken.

Git is asking you one question: which version of this line do you want?

Answer the question. Delete the markers. Save. Stage. Commit. Done.
