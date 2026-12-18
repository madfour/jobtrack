# JobTrack

JobTrack 是一个使用 Python 和 SQLite 编写的本地命令行求职投递管理器。

## 当前状态

项目正在逐步开发中。当前版本可以初始化本地 SQLite 数据库，并创建投递记录所需的数据表。

## 环境要求

- Python 3.10 或更高版本

## 初始化数据库

在项目根目录运行：

```bash
python -m jobtrack.cli init
```

默认数据库文件位于 `data/jobtrack.sqlite3`，不会提交到 Git。

## 投递状态

- `applied`：已投递
- `interview`：面试中
- `offer`：已获 offer
- `rejected`：未通过
- `withdrawn`：已撤回
