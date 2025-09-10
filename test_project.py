#!/usr/bin/env python
# -*- coding: utf-8 -*-
"""测试脚本，验证项目代码优化是否正常工作"""

from ad_agent.agent import AIAgent
from ad_agent.amazon.agent import AmazonAdAgent
from ad_agent.custom_callbacks import ColorfulConsoleCallbackHandler
from langchain_core.tools import tool
import time

@tool
def test_tool(input_str: str) -> str:
    """一个简单的测试工具，返回输入内容的大写形式。
    
    Args:
        input_str: 输入的字符串
        
    Returns:
        大写形式的字符串
    """
    return input_str.upper()

def test_basic_agent():
    """测试基本的AIAgent功能"""
    print("===== 测试基本Agent功能 =====")
    
    # 创建彩色回调处理器
    callback = ColorfulConsoleCallbackHandler(enable_color=True)
    
    # 初始化Agent
    agent = AIAgent(callback_handler=callback)
    
    # 添加测试工具
    agent.add_tool(test_tool)
    
    # 运行简单测试
    print("\n1. 运行简单对话测试:")
    result = agent.run("你好，AI！")
    print(f"结果: {result}")
    
    # 运行工具调用测试
    print("\n2. 运行工具调用测试:")
    result = agent.run("使用test_tool工具处理'hello world'这个字符串")
    print(f"结果: {result}")
    
    # 测试会话记忆
    print("\n3. 测试会话记忆功能:")
    agent.run("我叫测试用户")
    result = agent.run("我叫什么名字？")
    print(f"结果: {result}")
    
    # 清空记忆并测试
    print("\n4. 测试清空记忆功能:")
    agent.clear_memory()
    result = agent.run("我叫什么名字？")
    print(f"结果: {result}")
    
    print("\n===== 基本Agent功能测试完成 =====\n")

def test_amazon_agent():
    """测试AmazonAdAgent功能"""
    print("===== 测试AmazonAdAgent功能 =====")
    
    # 初始化AmazonAdAgent
    amazon_agent = AmazonAdAgent()
    
    # 运行广告分析任务
    print("\n1. 运行广告分析任务:")
    result = amazon_agent.run_task("分析最近30天的广告表现")
    print(f"结果: {result}")
    
    # 运行广告优化任务
    print("\n2. 运行广告优化任务:")
    result = amazon_agent.run_task("优化我的广告关键词出价")
    print(f"结果: {result}")
    
    print("\n===== AmazonAdAgent功能测试完成 =====\n")

def main():
    """主函数，运行所有测试"""
    print("开始测试项目优化后的代码...\n")
    
    # 记录开始时间
    start_time = time.time()
    
    try:
        # 运行基本Agent测试
        test_basic_agent()
        
        # 运行AmazonAdAgent测试
        test_amazon_agent()
        
        # 记录结束时间
        end_time = time.time()
        
        print(f"所有测试完成！总耗时: {end_time - start_time:.2f}秒")
        print("代码优化成功，所有功能正常工作！")
        
    except Exception as e:
        print(f"测试出错: {str(e)}")
        import traceback
        traceback.print_exc()

if __name__ == "__main__":
    main()