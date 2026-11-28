# Guide: build the irp2 repo step by step

The zip has the finished files in `irp2-project/`, but **no git history**. The rubric needs 8+ commits on 3+ different days, and that history has to be created by you, on real days, by adding the files gradually. Do not use `git add .` once for everything, and do not fake commit dates.

## 0. One-time setup (VS Code terminal)

```bash
git config --global user.name "Your Name"
git config --global user.email "you@example.com"
```

Unzip, then open the `irp2-project` folder in VS Code (File > Open Folder).
Keep a spare copy of the original folder (for example `irp2-project-final`) and copy files from it as the plan below says. Or simply move each file out and back in.

Easiest way: **delete the files from your working folder except the ones you are adding that day**, and copy them back from the spare copy as you go.

## 1. Create the repo

On github.com click New, name it `irp2-<yourrollno>` (the name in your brief was cut off, so use what your instructor asked for), set it to **Public**, and do not add a README or .gitignore. Then:

```bash
git init
git branch -M main
git remote add origin https://github.com/<username>/<repo-name>.git
```

## 2. Commit plan (9 commits, 3 days)

### Day 1 (today, Sat 28 Nov)
```bash
# commit 1 (on main)
git add .gitignore
git commit -m "Add .gitignore for Python and editor files"

# commit 2 (on main)
git add README.md
git commit -m "Add README with name, roll number and run instructions"
git push -u origin main

git checkout -b dev

# commit 3
git add problems/p1_reverse_words.py
git commit -m "Add p1: reverse word order"

# commit 4
git add tests/p1_input.txt tests/p1_expected.txt
git commit -m "Add test input and expected output for p1"
git push -u origin dev
```

### Day 2
```bash
git checkout dev

# commit 5
git add problems/p2_binary_search.py
git commit -m "Add p2: binary search without built-in search"

# commit 6
git add tests/p2_input.txt tests/p2_expected.txt
git commit -m "Add tests for p2"
git push
```

### Day 3
```bash
git checkout dev

# commit 7
git add problems/p3_digit_sum.py
git commit -m "Add p3: recursive digit sum"

# commit 8
git add tests/p3_input.txt tests/p3_expected.txt
git commit -m "Add tests for p3"

# commit 9
git add run_tests.py
git commit -m "Add run_tests.py to check all problems against expected output"
git push

# merge dev into main
git checkout main
git merge --no-ff dev -m "Merge dev into main"
git push
```

Before the final push, fill in your name and roll number in `README.md`; make that a separate commit (`git commit -am "Fill in name and roll number"`) if you like.

## 3. Check

```bash
git log --oneline --graph --all   # 9+ commits and a merge
git log --format="%ad %s" --date=short   # at least 3 different dates
python run_tests.py               # all PASS
```

Open the repo in a private browser window to confirm it is public.

## Running in VS Code

Open a file, press the Run button, type the input in the terminal. Or use `python problems/p1_reverse_words.py < tests/p1_input.txt`.
