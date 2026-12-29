# GitHub 小白入门（第 0 课）

> 目标：把 `D:\9981\GitHub项目\teleop-log-doctor` 这个脚手架，推到你的 GitHub 上。
> 做完之后：GitHub 上能看到 1 个仓库、1 次提交、CI 在跑。
> 全程大约 20–30 分钟。**遇到报错别自己硬扛，整段发我。**

---

## 1. 三个词，先搞懂

| 词 | 一句话 |
|---|---|
| **Git** | 装在你电脑上的「版本管理工具」：记录你每次改了什么（像一个可以回退的存档） |
| **GitHub** | 网站。把你电脑上的仓库复制一份放到网上，别人（和面试官）能看到 |
| **repository（仓库）** | 一个项目文件夹 + 它的全部历史记录 |

还有一个词：**commit（提交）** = 给当前状态拍一张带说明的"快照"。比如 `git commit -m "feat: CSV loader"`。

一张图记住四个命令：

```
工作区（你改的文件） --git add--> 暂存区 --git commit--> 本地仓库 --git push--> GitHub
```

---

## 2. 装 Git（Windows）

1. 打开 https://git-scm.com/download/win ，下载 **64-bit Git for Windows Setup**。
2. 双击安装，一路点 **Next**（默认选项就行，不用改）。
3. **关掉**你原来的 PowerShell/终端，重新打开一个（很重要，否则命令找不到）。
4. 检查是否装好，在终端输入：

```powershell
git --version
```

出现 `git version 2.x.x...` 就成功。

5. 告诉 Git 你是谁（写一次就行，以后不用再写）：

```powershell
git config --global user.name "Liao Xiang"
git config --global user.email "你的GitHub邮箱"
```

> 邮箱要和你注册 GitHub 的邮箱一致，这样提交才算在你名下。
> 顺手修一个中文显示问题：

```powershell
git config --global core.quotepath false
```

---

## 3. 建 GitHub 仓库

1. 没有账号先注册：https://github.com/signup （用户名建议用拼音/英文，比如 `liaoxiang-xx`）。
2. 右上角 **+** → **New repository**。
3. 填：
   - Repository name：`teleop-log-doctor`
   - 选 **Public**
   - **不要勾** "Add a README file"（我们本地已经有了，勾了会冲突）
   - 其他不动 → **Create repository**
4. 创建后会看到一个"空仓库"页面，上面有 `...or push an existing repository from the command line` 的提示——**这一步先不用点它**，后面我们自己敲。

---

## 4. 把本地项目推上去（复制粘贴，一行一行来）

打开 PowerShell，进入项目文件夹：

```powershell
cd "D:\9981\GitHub项目\teleop-log-doctor"
```

依次执行：

```powershell
git init
git add -A
git status
git commit -m "chore: initial scaffold (tests + sample data)"
git branch -M main
git remote add origin https://github.com/你的用户名/teleop-log-doctor.git
git push -u origin main
```

说明：

- `git init`：把这个文件夹变成 git 仓库（会多一个隐藏的 `.git` 文件夹，别删）。
- `git add -A`：把所有文件放进"暂存区"。
- `git status`：**看一眼**——应该是绿色的一串新文件；不该有 `.venv`、`__pycache__` 之类（有 `.gitignore` 帮你挡）。
- `git commit`：拍快照 + 写说明。
- `git branch -M main`：把分支名改成 GitHub 默认的 `main`（老版本 Git 叫 master，不改后面 push 会出问题）。
- `git remote add origin ...`：告诉本地"仓库放在 GitHub 的哪个地址"。
- `git push -u origin main`：推上去。**第一次会弹窗让你登录 GitHub**——用浏览器登录授权就行（不是输账号密码）。

成功后，回 GitHub 刷新页面，应该能看到你的所有文件。

---

## 5. 怎么确认你成功了

```powershell
git log --oneline
```

应该只看到一行，类似：

```
a1b2c3d chore: initial scaffold (tests + sample data)
```

再看 GitHub 仓库页：
- 文件都在；
- 顶部 commit 数 = 1；
- 上面 **Actions** 标签（第一次可能要等 1 分钟）出现 ✅ CI。

---

## 6. 常见报错

| 报错 | 意思 / 怎么办 |
|---|---|
| `git : 无法将"git"项识别为命令` | Git 没装好，或者终端没重开。重开 PowerShell 再试 |
| `Please tell me who you are` | 没做第 2 步的 `user.name/user.email` |
| `remote origin already exists` | 已经加过 remote 了。改地址：`git remote set-url origin https://...` |
| `src refspec main does not match any` | 没 commit 或分支不叫 main。先 `git log` 看有没有提交，再 `git branch -M main` |
| `repository not found` / `Authentication failed` | 地址里的用户名拼错，或者没登录。用 `git remote -v` 检查地址 |
| push 时让你输入密码 | 用弹出的浏览器登录；不行就用 GitHub 网页生成 Token 当密码，或者装 GitHub Desktop 登录 |
| 想撤销刚才的 add | `git restore --staged .`（只从暂存区拿回来，不删文件） |

---

## 7. 下一步（等你做完告诉我）

回复我三样：

1. 你的 GitHub 仓库链接
2. `git log --oneline` 的输出
3. 有没有报错（有就贴原文）

然后我们上**第 1 课**：打开 `tests/test_records.py`，自己写 `load_log`，让第一个测试变绿。

> 记住这条规矩：**每次改完代码，就 `git add -A` → `git commit -m "..."` → `git push`**。
> 面试官会翻你的 commit 历史——小而清楚的提交，比一次传一整个项目值钱。
