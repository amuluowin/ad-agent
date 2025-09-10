import json
from ad_agent.amazon import AmazonAdAgent

# 主函数：演示Amazon广告管理Agent的自主任务执行功能
def main():
    # 1. 创建Amazon广告管理Agent
    agent1 = AmazonAdAgent()
    # 注意：实际使用时需要在settings.yaml中配置大模型参数
    
    # 2. 演示任务1：分析特定广告活动的表现
    task1 = "分析campaign_1的广告表现数据，包括关键指标概览、趋势分析、存在的问题和具体的优化建议。"
    # 调用run_task方法，让大模型自主决定如何完成任务
    result1 = agent1.run_task(task1)
    
    agent2 = AmazonAdAgent()
    # 3. 演示任务2：创建新的广告活动
    task2 = "创建一个名为'冬季促销活动'的新广告活动，每日预算为100.0元。"
    # 调用run_task方法，让大模型自主决定如何完成任务
    result2 = agent2.run_task(task2)
    
    agent3 = AmazonAdAgent()
    # 4. 演示任务3：优化特定广告活动的关键词出价
    task3 = "分析campaign_1的关键词表现数据，并根据表现情况调整关键词出价，实现广告投放效果的优化。"
    # 调用run_task方法，让大模型自主决定如何完成任务
    result3 = agent3.run_task(task3)
    
    agent4 = AmazonAdAgent()
    # 5. 演示任务4：管理广告活动状态
    task4 = "查看所有广告活动的列表，并将campaign_2暂停。"
    # 调用run_task方法，让大模型自主决定如何完成任务
    result4 = agent4.run_task(task4)
    
    # 最终结果通过Agent的日志系统已经展示，这里不需要额外输出

if __name__ == "__main__":
    main()