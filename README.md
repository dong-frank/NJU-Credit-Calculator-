# 南京大学本科生学分计算器

这是一个简单的 Python 脚本，用于读取从本科生院导出的 Excel 格式的成绩单，并统计各类课程的学分情况，最后输出距离毕业要求的学分差距。

## 致谢

感谢小红书博主 [domo](https://www.xiaohongshu.com/explore/69a2b5c3000000001b015ddb?xsec_token=ABmuOSUFEBYQWIw-dJ4ZuAVkHMZRCwSvH9GGTlmJmrvTc=&xsec_source=pc_user) 分享的学分查询方法，本工具只是在其基础上完成学分的自动计算

![alt text](assets/process_overview.png)

## 环境准备

在使用之前，请确保已安装 Python，并安装以下依赖库：

```bash
pip install pandas openpyxl
```

## 成绩单获取
访问[南大本科生院教服平台](https://ehallapp.nju.edu.cn/jwapp/sys/cjcx/*default/index.do?amp_sec_version_=1#/cjcx)

![alt text](assets/grade_query_step1.jpg)

![alt text](assets/grade_query_step2.jpg)


## 毕业要求查询
访问[南京大学网上办事服务大厅](https://ehall.nju.edu.cn/ywtb-portal/official/index.html#/home/official_home)

![alt text](assets/graduation_requirement.jpg)

## 使用方法

### 基本用法

Excel 成绩单文件保存路径：

```bash
python main.py "D:\你的路径\全部成绩.xlsx"
```

### 自定义学分要求

你可以通过命令行参数修改默认的学分要求。

**示例：修改总学分要求为 160，选修学分要求为 40**

```bash
python main.py --total 160 --elective 40
```

**示例：指定文件并修改所有要求**

```bash
python main.py "score.xlsx" --total 160 --general 60 --major 55 --elective 35 --thesis 10
```

## 参数说明

23级软院毕业要求

| 参数 | 缩写 | 默认值 | 说明 |
| :--- | :--- | :--- | :--- |
| `file_path` | - | `D:\你的路径\全部成绩.xlsx` | Excel 成绩文件的路径（位置参数） |
| `--total` | - | 150 | 毕业总学分要求 |
| `--general` | - | 61 | 通识通修学分要求 |
| `--major` | - | 49 | 专业课程学分要求 |
| `--elective` | - | 34 | 选修课程学分要求 |
| `--thesis` | - | 6 | 毕业论文学分要求 |

## 查看帮助

查看完整的帮助信息：

```bash
python main.py --help
```
