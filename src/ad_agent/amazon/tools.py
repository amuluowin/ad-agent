import random
from datetime import datetime, timedelta
from typing import List, Dict, Any, Optional
from langchain_core.tools import tool
import os
import yaml

# 加载配置
def load_config(config_path="settings.yaml"):
    if not os.path.exists(config_path):
        # 如果配置文件不存在，返回默认配置
        return {
            'amazon': {
                'use_mock_data': True,
                'mock_data_days': 7
            }
        }
    
    with open(config_path, 'r', encoding='utf-8') as f:
        return yaml.safe_load(f)

# 获取配置
config = load_config()
AMAZON_CONFIG = config.get('amazon', {})
USE_MOCK_DATA = AMAZON_CONFIG.get('use_mock_data', True)
MOCK_DATA_DAYS = AMAZON_CONFIG.get('mock_data_days', 7)

# Mock数据 - 模拟Amazon广告数据
MOCK_CAMPAIGNS = [
    {
        "campaign_id": "campaign_1",
        "name": "Summer Sale 2023",
        "status": "active",
        "daily_budget": 100.0,
        "total_spend": 523.45,
        "clicks": 234,
        "impressions": 12567,
        "conversions": 15,
        "ctr": 1.86,
        "cpc": 2.24,
        "acos": 28.7,
        "roas": 3.48
    },
    {
        "campaign_id": "campaign_2",
        "name": "New Product Launch",
        "status": "paused",
        "daily_budget": 50.0,
        "total_spend": 134.67,
        "clicks": 45,
        "impressions": 3245,
        "conversions": 3,
        "ctr": 1.39,
        "cpc": 2.99,
        "acos": 45.2,
        "roas": 2.21
    },
    {
        "campaign_id": "campaign_3",
        "name": "Best Sellers",
        "status": "active",
        "daily_budget": 75.0,
        "total_spend": 892.34,
        "clicks": 342,
        "impressions": 18765,
        "conversions": 28,
        "ctr": 1.82,
        "cpc": 2.61,
        "acos": 22.3,
        "roas": 4.48
    }
]

# Mock关键词数据
MOCK_KEYWORDS = {
    "campaign_1": [
        {"keyword_id": "kw1_1", "keyword": "summer dress", "match_type": "broad", "bid": 1.5, "clicks": 120, "conversions": 8, "spend": 180.50},
        {"keyword_id": "kw1_2", "keyword": "sun hat", "match_type": "exact", "bid": 2.2, "clicks": 56, "conversions": 4, "spend": 123.20},
        {"keyword_id": "kw1_3", "keyword": "beach towel", "match_type": "phrase", "bid": 1.8, "clicks": 58, "conversions": 3, "spend": 104.40}
    ],
    "campaign_2": [
        {"keyword_id": "kw2_1", "keyword": "smartwatch pro", "match_type": "exact", "bid": 3.5, "clicks": 23, "conversions": 2, "spend": 80.50},
        {"keyword_id": "kw2_2", "keyword": "fitness tracker", "match_type": "broad", "bid": 2.0, "clicks": 22, "conversions": 1, "spend": 44.00}
    ],
    "campaign_3": [
        {"keyword_id": "kw3_1", "keyword": "coffee mug", "match_type": "phrase", "bid": 1.2, "clicks": 120, "conversions": 10, "spend": 144.00},
        {"keyword_id": "kw3_2", "keyword": "kitchen tool set", "match_type": "broad", "bid": 2.5, "clicks": 89, "conversions": 9, "spend": 222.50},
        {"keyword_id": "kw3_3", "keyword": "water bottle", "match_type": "exact", "bid": 1.8, "clicks": 133, "conversions": 9, "spend": 239.40}
    ]
}

# Mock广告效果历史数据生成器
def generate_historical_data(days: int = None) -> List[Dict[str, Any]]:
    """生成广告效果历史数据。
    
    Args:
        days: 数据天数，如果为None则使用配置文件中的mock_data_days
        
    Returns:
        按日期排序的历史数据列表
    """
    # 如果未指定天数，则使用配置中的默认值
    if days is None:
        days = MOCK_DATA_DAYS
    
    historical_data = []
    today = datetime.now().date()
    
    for i in range(days):
        date = (today - timedelta(days=i)).isoformat()
        for campaign in MOCK_CAMPAIGNS:
            if campaign["status"] == "active":
                # 为活跃广告活动生成历史数据，基于当前数据的随机波动
                base_spend = campaign["total_spend"] / days
                base_clicks = campaign["clicks"] / days
                base_conversions = campaign["conversions"] / days
                
                historical_data.append({
                    "date": date,
                    "campaign_id": campaign["campaign_id"],
                    "campaign_name": campaign["name"],
                    "spend": round(base_spend * (0.8 + random.random() * 0.4), 2),
                    "clicks": round(base_clicks * (0.8 + random.random() * 0.4)),
                    "impressions": round(campaign["impressions"] / days * (0.8 + random.random() * 0.4)),
                    "conversions": round(base_conversions * (0.8 + random.random() * 0.4)),
                    "ctr": round(random.uniform(1.2, 2.5), 2),
                    "cpc": round(random.uniform(2.0, 3.0), 2),
                    "acos": round(random.uniform(20.0, 35.0), 1),
                    "roas": round(random.uniform(2.8, 4.8), 2)
                })
    
    return sorted(historical_data, key=lambda x: x["date"])

@tool
def get_ad_performance(campaign_id: Optional[str] = None, days: int = None) -> Dict[str, Any]:
    """获取广告效果数据，可以指定特定广告活动或获取所有广告活动的效果。
    
    Args:
        campaign_id: 可选，广告活动ID，如果不指定则返回所有广告活动的数据
        days: 数据天数，如果为None则使用配置文件中的mock_data_days
        
    Returns:
        包含广告效果数据的字典
    """
    historical_data = generate_historical_data(days)
    
    if campaign_id:
        # 过滤特定广告活动的数据
        campaign_data = [d for d in historical_data if d["campaign_id"] == campaign_id]
        if not campaign_data:
            return {"error": f"Campaign {campaign_id} not found"}
        return {"campaign_id": campaign_id, "data": campaign_data}
    
    # 按广告活动分组返回所有数据
    result = {}
    for campaign in MOCK_CAMPAIGNS:
        campaign_data = [d for d in historical_data if d["campaign_id"] == campaign["campaign_id"]]
        result[campaign["campaign_id"]] = {
            "name": campaign["name"],
            "status": campaign["status"],
            "data": campaign_data
        }
    
    return result

@tool
def get_campaign_list(active_only: bool = True) -> List[Dict[str, Any]]:
    """获取广告活动列表，可以选择只返回活跃的广告活动。
    
    Args:
        active_only: 是否只返回活跃的广告活动，默认为True
        
    Returns:
        广告活动列表
    """
    if active_only:
        return [campaign for campaign in MOCK_CAMPAIGNS if campaign["status"] == "active"]
    return MOCK_CAMPAIGNS

@tool
def adjust_bid(campaign_id: str, keyword_id: str, new_bid: float) -> Dict[str, Any]:
    """调整关键词出价。
    
    Args:
        campaign_id: 广告活动ID
        keyword_id: 关键词ID
        new_bid: 新的出价金额
        
    Returns:
        操作结果
    """
    if campaign_id not in MOCK_KEYWORDS:
        return {"error": f"Campaign {campaign_id} not found"}
    
    for keyword in MOCK_KEYWORDS[campaign_id]:
        if keyword["keyword_id"] == keyword_id:
            old_bid = keyword["bid"]
            keyword["bid"] = new_bid
            return {
                "success": True,
                "campaign_id": campaign_id,
                "keyword_id": keyword_id,
                "keyword": keyword["keyword"],
                "old_bid": old_bid,
                "new_bid": new_bid
            }
    
    return {"error": f"Keyword {keyword_id} not found in campaign {campaign_id}"}

@tool
def pause_campaign(campaign_id: str) -> Dict[str, Any]:
    """暂停广告活动。
    
    Args:
        campaign_id: 广告活动ID
        
    Returns:
        操作结果
    """
    for campaign in MOCK_CAMPAIGNS:
        if campaign["campaign_id"] == campaign_id:
            if campaign["status"] == "paused":
                return {"success": True, "message": f"Campaign {campaign_id} was already paused"}
            campaign["status"] = "paused"
            return {"success": True, "message": f"Campaign {campaign_id} has been paused"}
    
    return {"error": f"Campaign {campaign_id} not found"}

@tool
def resume_campaign(campaign_id: str) -> Dict[str, Any]:
    """恢复（启用）广告活动。
    
    Args:
        campaign_id: 广告活动ID
        
    Returns:
        操作结果
    """
    for campaign in MOCK_CAMPAIGNS:
        if campaign["campaign_id"] == campaign_id:
            if campaign["status"] == "active":
                return {"success": True, "message": f"Campaign {campaign_id} was already active"}
            campaign["status"] = "active"
            return {"success": True, "message": f"Campaign {campaign_id} has been resumed"}
    
    return {"error": f"Campaign {campaign_id} not found"}

@tool
def create_campaign(name: str, daily_budget: float) -> Dict[str, Any]:
    """创建新的广告活动。
    
    Args:
        name: 广告活动名称
        daily_budget: 每日预算
        
    Returns:
        新建广告活动的信息
    """
    # 生成新的广告活动ID
    new_id = f"campaign_{len(MOCK_CAMPAIGNS) + 1}"
    
    new_campaign = {
        "campaign_id": new_id,
        "name": name,
        "status": "active",
        "daily_budget": daily_budget,
        "total_spend": 0.0,
        "clicks": 0,
        "impressions": 0,
        "conversions": 0,
        "ctr": 0.0,
        "cpc": 0.0,
        "acos": 0.0,
        "roas": 0.0
    }
    
    MOCK_CAMPAIGNS.append(new_campaign)
    MOCK_KEYWORDS[new_id] = []
    
    return {"success": True, "campaign": new_campaign}

@tool
def get_keyword_performance(campaign_id: str) -> Dict[str, Any]:
    """获取特定广告活动的关键词表现数据。
    
    Args:
        campaign_id: 广告活动ID
        
    Returns:
        关键词表现数据
    """
    if campaign_id not in MOCK_KEYWORDS:
        return {"error": f"Campaign {campaign_id} not found"}
    
    return {
        "campaign_id": campaign_id,
        "keywords": MOCK_KEYWORDS[campaign_id]
    }

@tool
def add_keyword(campaign_id: str, keyword: str, match_type: str = "broad", bid: float = 1.0) -> Dict[str, Any]:
    """向广告活动添加新关键词。
    
    Args:
        campaign_id: 广告活动ID
        keyword: 关键词
        match_type: 匹配类型，可选值: broad, phrase, exact
        bid: 出价金额
        
    Returns:
        添加结果
    """
    if campaign_id not in MOCK_KEYWORDS:
        return {"error": f"Campaign {campaign_id} not found"}
    
    # 检查匹配类型是否有效
    valid_match_types = ["broad", "phrase", "exact"]
    if match_type not in valid_match_types:
        return {"error": f"Invalid match type: {match_type}. Valid options are: {', '.join(valid_match_types)}"}
    
    # 生成关键词ID
    keyword_count = len(MOCK_KEYWORDS[campaign_id]) + 1
    keyword_id = f"kw{campaign_id.split('_')[-1]}_{keyword_count}"
    
    new_keyword = {
        "keyword_id": keyword_id,
        "keyword": keyword,
        "match_type": match_type,
        "bid": bid,
        "clicks": 0,
        "conversions": 0,
        "spend": 0.0
    }
    
    MOCK_KEYWORDS[campaign_id].append(new_keyword)
    
    return {"success": True, "keyword": new_keyword}

# 以下是新添加的工具函数，将agent.py中的方法转换为工具

@tool
def analyze_performance(campaign_id: Optional[str] = None, days: int = None) -> Dict[str, Any]:
    """分析广告表现数据。
    
    Args:
        campaign_id: 可选，广告活动ID，如果不指定则分析所有广告活动
        days: 分析的天数，如果为None则使用配置文件中的mock_data_days
        
    Returns:
        包含广告表现数据的字典，由大模型进行分析
    """
    # 获取广告表现数据
    historical_data = generate_historical_data(days)
    
    if campaign_id:
        # 过滤特定广告活动的数据
        campaign_data = [d for d in historical_data if d["campaign_id"] == campaign_id]
        if not campaign_data:
            return {"error": f"Campaign {campaign_id} not found"}
        return {"campaign_id": campaign_id, "data": campaign_data}
    
    # 按广告活动分组返回所有数据
    result = {}
    for campaign in MOCK_CAMPAIGNS:
        campaign_data = [d for d in historical_data if d["campaign_id"] == campaign["campaign_id"]]
        result[campaign["campaign_id"]] = {
            "name": campaign["name"],
            "status": campaign["status"],
            "data": campaign_data
        }
    
    return result

@tool
def get_optimization_data(campaign_id: str, days: int = None) -> Dict[str, Any]:
    """获取特定广告活动的优化数据。
    
    Args:
        campaign_id: 广告活动ID
        days: 分析的天数，如果为None则使用配置文件中的mock_data_days
        
    Returns:
        包含广告活动表现数据和关键词表现数据的字典
    """
    # 检查广告活动是否存在
    campaign_exists = False
    for campaign in MOCK_CAMPAIGNS:
        if campaign["campaign_id"] == campaign_id:
            campaign_exists = True
            break
    
    if not campaign_exists:
        return {"error": f"Campaign {campaign_id} not found"}
    
    # 获取广告活动表现数据
    historical_data = generate_historical_data(days)
    campaign_data = [d for d in historical_data if d["campaign_id"] == campaign_id]
    
    # 获取关键词表现数据
    keyword_data = MOCK_KEYWORDS.get(campaign_id, [])
    
    return {
        "campaign_id": campaign_id,
        "performance_data": campaign_data,
        "keyword_data": keyword_data
    }

@tool
def complete_task(message: str = "任务已完成") -> Dict[str, Any]:
    """当任务完成时调用此工具。
    
    当大模型判断任务已经完成，不需要再调用其他工具时，应该调用此工具。
    
    Args:
        message: 任务完成的消息，可选。
        
    Returns:
        包含任务完成信息的字典
    """
    return {
        "success": True,
        "message": message,
        "task_completed": True
    }