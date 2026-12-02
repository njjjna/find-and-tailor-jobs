# Find and Tailor Jobs / 求职检索与简历定制

一个可复用的 AI skill：依据使用者自己的材料与城市、岗位、薪资、毕业及签证条件检索职位，核验官方 JD，跟踪岗位变化，再按指定 JD 制作真实、可追溯的简历。

## 功能

- 按地点、岗位同义词、企业与子公司、毕业时间和薪资偏好检索；区分完整 JD、索引、招聘计划与第三方转载。
- 核验岗位职责、资格、开放状态、发布日期、截止日及官方链接；显示匹配证据、短板、未核实项和扫描覆盖范围。
- 保存本地私密岗位记录，区分新增、字段变化、未变化和本次未检索到；不会将未检索到视为下架。
- 将 JD 要求映射到 CV、项目和证书证据，按岗位改写简历，不编造经历或把模拟项目当生产工作。

## 安装与准备

1. 克隆本仓库，将整个目录放入你的 AI 助手支持的 skills 目录，保持 `SKILL.md`、`agents/`、`references/`、`scripts/` 结构。使用 ChatGPT Skills 的用户也可以按照产品界面提供的导入方式添加该目录。
2. 私下提供自己的简历和相关证据材料，并填写 [个人资料清单](references/profile-template.md) 中适用的条件。不要把真实个人资料、岗位记录或简历提交到这个公开仓库。
3. 使用有实时网络检索和文件生成能力的助手调用 `$find-and-tailor-jobs`，例如：“根据我的资料，检索武汉和苏州的数据分析与实施岗位，给出官方链接、资格、截止时间和短板。”或“按这份 JD 修改我上传的简历，并说明哪些要求缺少证据。”
4. 如需每天或每周自动运行，应另行在所用平台设置日程或自动化任务，并授予相应的检索、文件权限。安装 skill 本身不会后台运行，也不会自动投递。

## 离线差异记录

`python3 scripts/job_ledger.py --ledger /private/jobs.json --input /private/scan.json --changes /private/changes.json`

输入 JSON 格式与示例见 [ledger-format.md](references/ledger-format.md)。脚本只用 Python 标准库，不会联网；实时岗位检索和简历生成由执行这个 skill 的助手完成。

## 文件

- [SKILL.md](SKILL.md)：完整执行流程。
- `references/`：空白资料清单、岗位证据与评分、简历真实性规则、记录格式。
- `scripts/job_ledger.py`：离线去重和变化检测。

MIT License。
