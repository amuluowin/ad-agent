from typing import List, Dict, Any, Optional, Callable
from ad_agent.agent import AIAgent
from ad_agent.custom_callbacks import ColorfulConsoleCallbackHandler
from langchain_core.messages import HumanMessage
from .tools import (
    get_ad_performance,
    get_campaign_list,
    get_keyword_performance,
    adjust_bid,
    create_campaign,
    add_keyword,
    pause_campaign,
    resume_campaign,
    analyze_performance,
    get_optimization_data,
    complete_task
)

class AmazonAdAgent(AIAgent):
    """Amazon广告管理Agent，专门用于分析广告数据和管理Amazon广告活动。"""
    
    def __init__(self, config_path: str = "settings.yaml", custom_tools: Optional[List[Callable]] = None):
        """初始化AmazonAdAgent。
        
        Args:
            config_path: 配置文件路径
            custom_tools: 可选的自定义工具列表
        """
        # 初始化自定义回调处理器
        callback_handler = ColorfulConsoleCallbackHandler()
        
        # 定义Amazon广告管理工具列表
        amazon_tools = [
            get_ad_performance,
            get_campaign_list,
            get_keyword_performance,
            adjust_bid,
            create_campaign,
            add_keyword,
            pause_campaign,
            resume_campaign,
            analyze_performance,
            get_optimization_data,
            complete_task
        ]
        
        # 合并自定义工具
        tools = amazon_tools
        if custom_tools:
            tools.extend(custom_tools)
        
        # 调用父类构造函数初始化
        super().__init__(
            config_path=config_path,
            tools=tools,
            callback_handler=callback_handler
        )
    
    def run_task(self, task_description: str) -> str:
        """运行一个任务，由大模型决定如何调用工具来完成任务。
        
        Args:
            task_description: 任务描述，例如"分析campaign_1的广告表现"、"创建一个新的广告活动"
            
        Returns:
            任务完成的结果或最终答案
        """
        # 使用回调处理器记录任务开始信息
        self.callback_handler.log_task_start(task_description)
        
        try:
            # 使用父类的agent_executor执行任务
            # 这将允许大模型自主决定调用哪些工具，进行多轮工具调用
            result = self.run(task_description)
            
            self.callback_handler.log_task_end(result)
            return result
        except Exception as e:
            error_msg = f"任务执行出错: {str(e)}"
            self.callback_handler.log_error("任务错误", error_msg)
            return error_msg
    
    def should_auto_execute_optimizations(self) -> bool:
        """检查是否应该自动执行优化操作。
        
        Returns:
            bool: 如果配置中设置了auto_execute_optimizations为True，则返回True；否则返回False
        """
        # 调用父类方法获取配置值
        return self.get_auto_execute_optimizations()