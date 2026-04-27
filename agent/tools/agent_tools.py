from langchain_core.documents import Document
from langchain_core.tools import tool
from rag.rag_service import RagSummarizeService

rag = RagSummarizeService()

@tool(description="从向量检索中检索参考资料")
def rag_summarize(query:str)->list[Document]:
    return rag.rag_summerize(query)

@tool(description="从制定存档存档数据中获得剧本模式，以字符串格式返回")
def get_current_story(story:str)->str:
    return f"当前存档{story}当前故事剧本为兰迪叙述残暴狂飙难度"

@tool(description="从存档数据中获得当前正在事件日志，以字符串格式返回")
def get_current_event(story:str)->str:
    return f"当前存档{story}正在经历袭击事件和枯萎病事件"

@tool(description="从存档数据中获得存档id，以字符串格式返回")
def get_save_id()->str:
    return "778912348489"

@tool(description="从存档数据中当前游戏日期，以字符串格式返回")
def get_current_date(story:str)->str:
    return f"当前存档{story}时间为：赫象十一日"

@tool(description="从存档数据中当前存档全部事件日志，以字符串格式返回")
def fetch_external_data(story:str)->str:
    return f"当前存档{story}事件：赫象一日：经历逃生舱坠落;赫象三日：房屋坍塌；赫象三日：远古威胁；赫象十日：袭击；赫象十一日：枯萎病"


@tool(description="无入参，触发底层中间件，为环世界存档报告、数据统计、月度汇总场景自动注入专属上下文，切换报告专属回答逻辑")
def fill_context_for_report():
    return "fill_context_for_report已经调用"


