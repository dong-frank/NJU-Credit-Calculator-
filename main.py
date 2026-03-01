import pandas as pd
import os
import argparse

# 默认配置 南大23级软院
DEFAULT_TOTAL_CREDITS = 150
DEFAULT_GENERAL_CREDITS = 61
DEFAULT_MAJOR_CREDITS = 49
DEFAULT_ELECTIVE_CREDITS = 34
DEFAULT_THESIS_CREDITS = 6

def read_excel_file(file_path):
    """
    读取Excel文件并返回DataFrame
    
    参数:
    file_path (str): Excel文件的路径
    
    返回:
    pd.DataFrame: 包含Excel数据的DataFrame，如果读取失败返回None
    """
    if not os.path.exists(file_path):
        print(f"错误: 文件 '{file_path}' 不存在")
        return None
    
    try:
        df = pd.read_excel(file_path, engine='openpyxl')
        return df
    except Exception as e:
        print(f"读取Excel文件时发生错误: {e}")
        return None

if __name__ == "__main__":
    parser = argparse.ArgumentParser(description="学分统计工具")
    
    # 定义命令行参数
    parser.add_argument("file_path", 
                        nargs='?', 
                        default="/mnt/d/Frank/Downloads/全部成绩.xlsx",
                        help="Excel成绩文件的路径")
    parser.add_argument("--total", type=float, default=DEFAULT_TOTAL_CREDITS, help=f"总学分要求 (默认: {DEFAULT_TOTAL_CREDITS})")
    parser.add_argument("--general", type=float, default=DEFAULT_GENERAL_CREDITS, help=f"通识通修学分要求 (默认: {DEFAULT_GENERAL_CREDITS})")
    parser.add_argument("--major", type=float, default=DEFAULT_MAJOR_CREDITS, help=f"专业课程学分要求 (默认: {DEFAULT_MAJOR_CREDITS})")
    parser.add_argument("--elective", type=float, default=DEFAULT_ELECTIVE_CREDITS, help=f"选修课程学分要求 (默认: {DEFAULT_ELECTIVE_CREDITS})")
    parser.add_argument("--thesis", type=float, default=DEFAULT_THESIS_CREDITS, help=f"毕业论文学分要求 (默认: {DEFAULT_THESIS_CREDITS})")

    args = parser.parse_args()

    file_path = args.file_path
    
    # 使用参数覆盖默认值
    total_required = args.total
    general_required = args.general
    major_required = args.major
    elective_required = args.elective
    thesis_required = args.thesis
    
    COL_CREDIT = '学分'
    COL_TYPE = '课程性质'
    COL_NAME = '课程名'

    df = read_excel_file(file_path)
    
    if df is not None:
        
        # 1. 检查必要的列是否存在
        missing_cols = [col for col in [COL_CREDIT, COL_TYPE] if col not in df.columns]
        if missing_cols:
            print(f"错误: Excel文件中缺少以下列: {missing_cols}")
            print(f"当前文件包含的列: {list(df.columns)}")
        else:

            total_credits = df[COL_CREDIT].sum()

            type_summary = df.groupby(COL_TYPE)[COL_CREDIT].sum()

            def get_credits(key):
                return type_summary.get(key, 0)

            current_general = get_credits("通修") + get_credits("通识")
            current_major = get_credits("平台") + get_credits("核心")
            current_elective = get_credits("选修")
            
            total_diff = total_required - total_credits
            general_diff = general_required - current_general
            major_diff = major_required - current_major
            elective_diff = elective_required - current_elective
            
            print("\n" + "="*70)
            print(f"{'毕业学分差距统计':^60}")
            print("="*70)
            print(f"{'类别':<12} | {'要求':<8} | {'已修':<8} | {'还差':<8} | {'状态'}")
            print("-" * 70)
            
            def print_row(category, required, current, diff):
                remaining = max(0, diff)
                status = "✅ 完成" if remaining <= 0 else "⚠️  未完成"
                print(f"{category:<12} | {required:<8} | {current:<8} | {remaining:<8} | {status}")

            print_row("总学分", total_required, total_credits, total_diff)
            print("-" * 70)
            print_row("通识通修", general_required, current_general, general_diff)
            print_row("专业课程", major_required, current_major, major_diff)
            print_row("选修课程", elective_required, current_elective, elective_diff)
            print_row("毕业论文", thesis_required, 0, thesis_required) # 假设毕业论文还未开始
            print("-" * 70)



            



