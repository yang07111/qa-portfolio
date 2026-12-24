# qa-portfolio

软件测试 / 自动化测试个人项目。

> 当前状态：Day 3 已完成，接口自动化测试 10 条通过。

## 技术栈

- Python 3.12.9
- Pytest 9.2.0
- Requests 2.34.2
- Playwright 1.66.1
- Pytest-HTML 4.2.0
- Git 2.56.1
- GitHub Actions（第 5 天接入）

## 运行环境

项目虚拟环境位于：

```text
D:\qa-portfolio\.venv
```

依赖：

```powershell
.\.venv\Scripts\python.exe -m pip install -r requirements.txt
```

Playwright 浏览器：

```text
D:\Tools\ms-playwright
```

如果当前终端找不到 `python` / `git`，关闭并重新打开终端；或直接使用：

```powershell
D:\qa-portfolio\.venv\Scripts\python.exe
D:\Tools\Git\cmd\git.exe
```

## 接口自动化测试（Day 3）

测试代码位于 `api_tests/`：

- `test_health.py`：健康检查、登录成功、登录失败；
- `test_bookings.py`：查询、创建、PUT、PATCH、DELETE、不存在 ID 的 404；
- `conftest.py`：`auth_headers`、`booking_payload`、`created_booking` fixture，创建的数据会自动清理。

运行：

```powershell
.\.venv\Scripts\python.exe -m pytest -m api -q
```

当前结果：`10 passed`。

运行证据：`docs/images/day3-pytest-10-passed.png`

## 目录

```text
api_tests/   接口自动化测试
ui_tests/    Web UI 自动化测试
pages/       Page Object 页面对象
config/      配置
utils/       工具函数
docs/        测试计划、用例、缺陷、报告
learning/    Python 小练习
reports/     测试报告
```

## 当前进度

- [x] 安装 Python、Git、VS Code、Postman
- [x] 创建虚拟环境并安装测试依赖
- [x] 安装 Playwright Chromium
- [x] 测试基础与用例设计
- [x] 接口自动化
- [ ] UI 自动化
- [ ] CI 与项目文档
- [ ] 简历与投递
