from langchain_core.tools import tool


@tool
def search_web(query: str) -> str:
    """搜索网络获取信息"""
    try:
        # 注意：实际使用时需要替换为真实的搜索引擎API
        # 这里只是一个示例实现
        return f"搜索结果（模拟）: 关于'{query}'的信息可以在多个来源找到，包括维基百科、百度百科等。\n由于是模拟环境，无法提供真实的搜索结果。"
    except Exception as e:
        return f"搜索失败: {str(e)}"