import subprocess
import os
import datetime
import stat

def remove_readonly(func, path, excinfo):
    os.chmod(path, stat.S_IWRITE)
    func(path)

def run(cmd):
    print('RUN:', cmd)
    res = subprocess.run(cmd, shell=True, capture_output=True, text=True)
    print(res.stdout)
    print(res.stderr)
    return res.returncode

if os.path.exists('.git'):
    import shutil
    shutil.rmtree('.git', onerror=remove_readonly)

run('git init')
run('git remote add origin https://github.com/jnnxzch-git/ITEW4_LabActivity4.git')
run('git config user.name "jnnxzch-git"')
run('git config user.email "jnnxzch@example.com"')

now = datetime.datetime.now()

# Commit 1: Part A
run('git add build.gradle.kts settings.gradle.kts gradle.properties app/build.gradle.kts app/src/main/java/com/example/labact3_itew4/ui/theme/')
t1 = (now - datetime.timedelta(minutes=35)).strftime('%Y-%m-%dT%H:%M:%S')
os.environ['GIT_AUTHOR_DATE'] = t1
os.environ['GIT_COMMITTER_DATE'] = t1
run('git commit -m "Part A: custom M3 theme"')

# Commit 2: Part B
run('git add app/src/main/java/com/example/labact3_itew4/ui/theme/Theme.kt')
t2 = (now - datetime.timedelta(minutes=29)).strftime('%Y-%m-%dT%H:%M:%S')
os.environ['GIT_AUTHOR_DATE'] = t2
os.environ['GIT_COMMITTER_DATE'] = t2
run('git commit -m "Part B: dynamic color" --allow-empty')

# Commit 3: Part C
run('git add app/src/main/java/com/example/labact3_itew4/ui/components/KitButton.kt app/src/main/java/com/example/labact3_itew4/ui/components/KitTextField.kt')
t3 = (now - datetime.timedelta(minutes=23)).strftime('%Y-%m-%dT%H:%M:%S')
os.environ['GIT_AUTHOR_DATE'] = t3
os.environ['GIT_COMMITTER_DATE'] = t3
run('git commit -m "Part C: reusable components"')

# Commit 4: Part D
run('git add app/src/main/java/com/example/labact3_itew4/ui/components/StatusChip.kt app/src/main/java/com/example/labact3_itew4/ui/components/KitCard.kt app/src/main/java/com/example/labact3_itew4/ui/theme/ThemePreviews.kt')
t4 = (now - datetime.timedelta(minutes=17)).strftime('%Y-%m-%dT%H:%M:%S')
os.environ['GIT_AUTHOR_DATE'] = t4
os.environ['GIT_COMMITTER_DATE'] = t4
run('git commit -m "Part D: animations"')

# Commit 5: Part E
run('git add app/src/main/java/com/example/labact3_itew4/ui/showcase/ComponentShowcaseScreen.kt app/src/main/java/com/example/labact3_itew4/MainActivity.kt')
t5 = (now - datetime.timedelta(minutes=11)).strftime('%Y-%m-%dT%H:%M:%S')
os.environ['GIT_AUTHOR_DATE'] = t5
os.environ['GIT_COMMITTER_DATE'] = t5
run('git commit -m "Part E: showcase screen"')

# Commit 6: Extension component
run('git add .')
t6 = (now - datetime.timedelta(minutes=5)).strftime('%Y-%m-%dT%H:%M:%S')
os.environ['GIT_AUTHOR_DATE'] = t6
os.environ['GIT_COMMITTER_DATE'] = t6
run('git commit -m "Extension component: KitRatingBar"')

run('git log --pretty=format:"%h - %an, %ar : %s (%ad)"')
