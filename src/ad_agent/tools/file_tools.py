from langchain_core.tools import tool
import os


@tool
def read_file(file_path: str) -> str:
    """读取指定路径的文件内容"""
    try:
        if not os.path.exists(file_path):
            return f"文件不存在: {file_path}"
        with open(file_path, 'r', encoding='utf-8') as f:
            content = f.read()
        return f"文件内容:\n{content}"
    except Exception as e:
        return f"读取文件失败: {str(e)}"


@tool
def write_file(file_path: str, content: str, overwrite: bool = False) -> str:
    """写入内容到指定文件"""
    try:
        if os.path.exists(file_path) and not overwrite:
            return f"文件已存在，请设置overwrite=True来覆盖"
        # 确保目录存在
        os.makedirs(os.path.dirname(file_path), exist_ok=True)
        with open(file_path, 'w', encoding='utf-8') as f:
            f.write(content)
        return f"文件写入成功: {file_path}"
    except Exception as e:
        return f"写入文件失败: {str(e)}"