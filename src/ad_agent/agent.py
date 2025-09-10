import os
import yaml
from langchain_openai import ChatOpenAI
from langchain_core.messages import HumanMessage, AIMessage, SystemMessage
from langchain_core.prompts import ChatPromptTemplate, MessagesPlaceholder
from langchain_core.tools import tool
from langchain.agents import AgentExecutor, create_openai_tools_agent
from langchain.memory import ConversationBufferMemory
from ad_agent.custom_callbacks import ColorfulConsoleCallbackHandler


class AIAgent:
    def __init__(self, config_path="settings.yaml", tools=None, callback_handler=None):
        # 加载配置
        self.config = self._load_config(config_path)
        
        # 初始化LLM
        self.llm = self._init_llm()
        
        # 初始化工具
        self.tools = tools or []
        
        # 初始化内存，使用配置中的max_history_messages
        max_history = self.config.get('agent', {}).get('max_history_messages', 10)
        self.memory = ConversationBufferMemory(
            memory_key="chat_history", 
            return_messages=True,
            k=max_history
        )
        
        # 存储回调处理器
        self.callback_handler = callback_handler or ColorfulConsoleCallbackHandler()
        
        # 初始化agent
        self.agent = self._init_agent()
        
        # 初始化agent执行器
        self.agent_executor = self._init_agent_executor()
    
    def _load_config(self, config_path):
        """加载配置文件"""
        if not os.path.exists(config_path):
            raise FileNotFoundError(f"配置文件不存在: {config_path}")
        
        with open(config_path, 'r', encoding='utf-8') as f:
            return yaml.safe_load(f)
    
    def _init_llm(self):
        """初始化语言模型"""
        openai_config = self.config.get('openai', {})
        return ChatOpenAI(
            model=openai_config.get('model', 'gpt-4o'),
            api_key=openai_config.get('api_key'),
            base_url=openai_config.get('base_url', 'https://api.openai.com/v1'),
            temperature=openai_config.get('temperature', 0.7)
        )
    
    def _init_agent(self):
        """初始化agent"""
        # 创建提示模板
        prompt = ChatPromptTemplate.from_messages([
            ("system", "你是一个有用的AI助手，你可以使用工具来帮助用户完成任务。请根据用户的问题和可用工具，决定是否使用工具以及使用哪种工具。"),
            MessagesPlaceholder(variable_name="chat_history"),
            ("human", "{input}"),
            MessagesPlaceholder(variable_name="agent_scratchpad"),
        ])
        
        # 创建agent
        return create_openai_tools_agent(self.llm, self.tools, prompt)
    
    def _init_agent_executor(self):
        """初始化agent执行器"""
        # 获取verbose配置，默认为True
        verbose = self.config.get('agent', {}).get('verbose', True)
        
        # 创建AgentExecutor
        agent_executor = AgentExecutor(
            agent=self.agent,
            tools=self.tools,
            memory=self.memory,
            verbose=verbose,  # 使用配置中的verbose值
            handle_parsing_errors=True,
            callbacks=[self.callback_handler]
        )
        
        return agent_executor
    
    def add_tool(self, tool):
        """添加工具"""
        self.tools.append(tool)
        # 重新初始化agent和执行器
        self.agent = self._init_agent()
        self.agent_executor = self._init_agent_executor()
    
    def add_tools(self, tools):
        """添加多个工具"""
        self.tools.extend(tools)
        # 重新初始化agent和执行器
        self.agent = self._init_agent()
        self.agent_executor = self._init_agent_executor()
    
    def run(self, input_text):
        """运行agent"""
        try:
            # 在config中传递回调处理器以确保所有回调方法被调用
            config = {"callbacks": [self.callback_handler]}
            
            result = self.agent_executor.invoke(
                {
                    "input": input_text
                },
                config=config
            )
            return result.get('output', '无响应')
        except Exception as e:
            return f"执行出错: {str(e)}"
    
    def clear_memory(self):
        """清空内存"""
        self.memory.clear()
        
    def set_callback_handler(self, callback_handler):
        """更新回调处理器并重新初始化agent_executor
        
        Args:
            callback_handler: 新的回调处理器实例
        """
        self.callback_handler = callback_handler
        # 重新初始化agent_executor以使用新的回调处理器
        self.agent = self._init_agent()
        self.agent_executor = self._init_agent_executor()
        
    def get_auto_execute_optimizations(self):
        """获取是否自动执行优化建议的配置"""
        return self.config.get('agent', {}).get('auto_execute_optimizations', False)