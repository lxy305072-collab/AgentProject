"""
总结服务类：用户提问，搜索参考资料，将提问和参考资料提交给模型，让模型自己总结回复
"""
from langchain_core.documents import Document
from langchain_core.output_parsers import StrOutputParser
from langchain_core.prompts import PromptTemplate
from model.factory import chat_model
from rag.vector_store import VectorStoreService
from utils.prompt_loader import load_rag_prompts


def print_prompt(prompt):
    print("="*20)
    print(prompt.to_string())
    print("="*20)
    return prompt

class RagSummarizeService(object):
    def __init__(self):
        self.vector_store = VectorStoreService()
        self.retriever = self.vector_store.get_retriever()
        self.prompt_text = load_rag_prompts()
        self.prompt_template = PromptTemplate.from_template(self.prompt_text)
        self.model = chat_model
        self.chain = self._init_chain()

    def _init_chain(self):
        chain = self.prompt_template | print_prompt | self.model | StrOutputParser()
        return chain


    def retriever_docs(self,query: str) ->list[Document]:
        """创建检索函数"""
        return self.retriever.invoke(query)

    def rag_summarize(self,query: str) ->str:
        """执行rag功能"""
        context_docs = self.retriever_docs(query) #获取检索的参考资料

        context = ""
        counter = 0
        for doc in context_docs: #把document资料拼接成字符串
            counter += 1
            context +=f"【参考资料{counter}】：参考资料：{doc.page_content} | 参考元数据：{doc.metadata}\n"

        # 兼容处理：无检索结果时给默认上下文，避免模型无参考
        if not context:
            context = "暂无相关参考资料"

        return self.chain.invoke(
            {
                "input": query,
                "context": context
            }
        )        #关键字与提示词模板对应




if __name__ == '__main__':
    rag = RagSummarizeService()
    print(rag.rag_summarize("小户型适合哪种扫地机器人"))



























