from .file_tools import read_file, write_file
from .web_tools import search_web
from .utility_tools import get_current_time, calculate, get_weather


def get_all_tools():
    """获取所有可用工具的列表"""
    return [
        read_file,
        write_file,
        search_web,
        get_current_time,
        calculate,
        get_weather
    ]