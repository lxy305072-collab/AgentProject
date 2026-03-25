"""
为整个工程提供统一的绝对路径
"""
import os


def get_project_toot() ->str:
    """
    获取工程所在根目录
    :return: 字符串根目录
    原理：基于当前文件的绝对路径，向上推导到工程根目录
    """
    #当前文件夹（path_tools.py）的绝对路径
    current_file = os.path.abspath(__file__) #__file__表示当前文件
    # 当前文件所在目录（utils/）
    current_dir = os.path.dirname(current_file)
    # 工程根目录（utils/ 的上一级）
    project_root = os.path.dirname(current_dir)

    return project_root

def get_abs_path(relative_path) -> str:
    """
    将工程内的相对路径转为绝对路径（统一路径基准）
    :param relative_path: 相对于工程根目录的路径，如 "config/rag.yml"
    :return: 绝对路径
    """
    project_root = get_project_toot()
    return os.path.join(project_root, relative_path)

if __name__ == '__main__':
    print(get_abs_path(__file__))






