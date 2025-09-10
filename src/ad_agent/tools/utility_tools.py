from langchain_core.tools import tool
import os
from datetime import datetime


@tool
def get_current_time() -> str:
    """获取当前时间"""
    try:
        now = datetime.now()
        return f"当前时间: {now.strftime('%Y-%m-%d %H:%M:%S')}"
    except Exception as e:
        return f"获取时间失败: {str(e)}"


@tool
def calculate(expression: str) -> str:
    """计算数学表达式"""
    try:
        # 简单的表达式计算，实际应用中需要更复杂的解析
        # 注意：使用eval存在安全风险，实际应用中需要使用更安全的计算方式
        result = eval(expression)
        return f"计算结果: {expression} = {result}"
    except Exception as e:
        return f"计算失败: {str(e)}"


@tool
def get_weather(location: str) -> str:
    """获取指定地点的天气信息"""
    try:
        # 模拟天气数据
        weathers = {
            "北京": "晴朗，温度25℃，湿度40%",
            "上海": "多云，温度28℃，湿度60%",
            "广州": "雷阵雨，温度32℃，湿度75%",
            "深圳": "晴朗，温度30℃，湿度65%",
            "杭州": "小雨，温度24℃，湿度70%"
        }
        return f"{location}的天气: {weathers.get(location, '未知，建议查询其他来源')}"
    except Exception as e:
        return f"获取天气失败: {str(e)}"