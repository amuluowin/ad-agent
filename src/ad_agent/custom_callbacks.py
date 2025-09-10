from langchain_core.callbacks import BaseCallbackHandler
from langchain_core.messages import HumanMessage, AIMessage, SystemMessage
from loguru import logger
from typing import Any, Dict, List, Optional, Union

class ColorfulConsoleCallbackHandler(BaseCallbackHandler):
    """美化控制台日志输出的回调处理器。"""
    
    # ANSI颜色代码
    COLORS = {
        'system': '\033[38;5;20m',  # 深蓝色
        'user': '\033[38;5;117m',   # 蓝色
        'ai': '\033[38;5;40m',      # 绿色
        'tool': '\033[38;5;214m',   # 橙色
        'error': '\033[38;5;196m',  # 红色
        'success': '\033[38;5;34m', # 绿色
        'info': '\033[38;5;37m',    # 青色
        'reset': '\033[0m'          # 重置颜色
    }
    
    # 日志图标
    ICONS = {
        'system': '⚙️',    # 系统设置图标
        'user': '👤',      # 用户图标
        'ai': '🤖',        # AI机器人图标
        'tool': '🔧',      # 工具图标
        'error': '❌',     # 错误图标
        'success': '✅',   # 成功图标
        'info': 'ℹ️',      # 信息图标
        'task': '📋',      # 任务图标
        'chain': '🔗',     # 链图标
    }
    
    def __init__(self, enable_color: bool = True):
        """初始化回调处理器。
        
        Args:
            enable_color: 是否启用颜色输出
        """
        self.enable_color = enable_color
    
    def _colorize(self, text: str, color: str) -> str:
        """为文本添加颜色。"""
        if self.enable_color:
            return f"{self.COLORS[color]}{text}{self.COLORS['reset']}"
        return text
    
    def _log(self, title: str, content: Any, color: str, title_color: Optional[str] = None, icon_type: Optional[str] = None):
        """使用loguru记录日志信息。"""
        title_color = title_color or color
        
        # 选择合适的图标
        icon = self.ICONS.get(icon_type or color, '')
        
        # 格式化标题和内容
        formatted_title = f"{icon} [{title}]"
        
        # 使用loguru记录不同级别的日志
        if self.enable_color:
            # 有颜色的输出
            color_code = self.COLORS.get(color, self.COLORS['reset'])
            reset_code = self.COLORS['reset']
            logger.info(f"{color_code}{formatted_title}{reset_code}")
            logger.info(f"{color_code}{str(content)}{reset_code}")
        else:
            # 无颜色的输出
            logger.info(formatted_title)
            logger.info(str(content))
    
    def log_task_start(self, task_description: str):
        """记录任务开始信息。"""
        self._log("开始任务", task_description, 'info', 'success', 'task')
        self._log("分隔线", "=" * 80, 'info')
    
    def log_task_end(self, result: str):
        """记录任务结束信息。"""
        self._log("分隔线", "=" * 80, 'info')
        self._log("任务完成", result, 'success', 'task')
    
    def log_tool_call(self, tool_name: str, tool_input: Any):
        """记录工具调用信息。"""
        self._log(f"工具调用 ({tool_name})", f"输入: {tool_input}", 'tool', icon_type='tool')
    
    def log_tool_result(self, tool_name: str, result: Any):
        """记录工具执行结果。"""
        self._log(f"工具执行结果 ({tool_name})", str(result), 'tool', icon_type='tool')
    
    def log_llm_call(self, prompt: str):
        """记录大模型调用信息。"""
        self._log("调用大模型", f"提示内容:\n{prompt[:200]}...", 'ai', 'info', 'ai')
    
    def log_llm_response(self, response: str):
        """记录大模型响应信息。"""
        self._log("大模型响应", f"{response[:200]}...", 'ai', icon_type='ai')
    
    def log_error(self, error_type: str, message: str):
        """记录错误信息。"""
        self._log(error_type, message, 'error', icon_type='error')
    
    def on_chat_model_start(
        self, serialized: Dict[str, Any], messages: List[List[Union[HumanMessage, AIMessage, SystemMessage]]], **kwargs: Any
    ) -> Any:
        """当聊天模型开始运行时调用。"""
        # 打印用户消息（如果有）
        if messages and messages[0]:
            for msg in messages[0]:
                if isinstance(msg, HumanMessage):
                    self._log("用户输入", msg.content, 'user', icon_type='user')
                elif isinstance(msg, SystemMessage):
                    self._log("系统提示", msg.content, 'system', icon_type='system')
    
    def on_llm_end(self, response: Any, **kwargs: Any) -> Any:
        """当LLM结束运行时调用。"""
        # 打印模型输出
        if hasattr(response, 'generations') and response.generations:
            for generation in response.generations:
                for message in generation:
                    if hasattr(message, 'message') and hasattr(message.message, 'content'):
                        content = message.message.content
                        if hasattr(message.message, 'tool_calls') and message.message.tool_calls:
                            tool_calls = message.message.tool_calls
                            self._log("模型输出(工具调用)", f"内容: {content}\n工具调用: {tool_calls}", 'ai', icon_type='ai')
                        else:
                            self._log("模型输出", content, 'ai', icon_type='ai')
    
    def on_tool_start(
        self, serialized: Dict[str, Any], input_str: str, **kwargs: Any
    ) -> Any:
        """当工具开始运行时调用。"""
        tool_name = serialized.get('name', '未知工具')
        self._log(f"工具调用 ({tool_name})", f"输入: {input_str}", 'tool', icon_type='tool')
    
    def on_tool_end(self, output: str, **kwargs: Any) -> Any:
        """当工具结束运行时调用。"""
        # 从kwargs中获取工具名称（如果有）
        tool_name = kwargs.get('name', kwargs.get('serialized', {}).get('name', '未知工具'))
        self._log(f"工具执行结果 ({tool_name})", output, 'tool', icon_type='tool')
    
    def on_chain_start(
        self, serialized: Dict[str, Any], inputs: Dict[str, Any], **kwargs: Any
    ) -> Any:
        """当链开始运行时调用。"""
        chain_name = serialized.get('name', '未知链')
        # 仅打印重要的输入信息，避免过于冗长
        if 'input' in inputs:
            self._log(f"链开始 ({chain_name})", inputs['input'], 'info', icon_type='chain')
    
    def on_chain_end(self, outputs: Dict[str, Any], **kwargs: Any) -> Any:
        """当链结束运行时调用。"""
        # 打印链的输出结果
        if 'output' in outputs:
            self._log("链输出", outputs['output'], 'success', icon_type='chain')
    
    def on_llm_error(
        self, error: Union[Exception, KeyboardInterrupt], **kwargs: Any
    ) -> Any:
        """当LLM发生错误时调用。"""
        self._log("LLM错误", str(error), 'error', icon_type='error')
    
    def on_tool_error(
        self, error: Union[Exception, KeyboardInterrupt], **kwargs: Any
    ) -> Any:
        """当工具发生错误时调用。"""
        self._log("工具错误", str(error), 'error', icon_type='error')
    
    def on_chain_error(
        self, error: Union[Exception, KeyboardInterrupt], **kwargs: Any
    ) -> Any:
        """当链发生错误时调用。"""
        self._log("链错误", str(error), 'error', icon_type='error')