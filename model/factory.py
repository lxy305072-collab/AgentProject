"""
模型工厂代码
"""
from abc import ABC, abstractmethod
from typing import Optional

from langchain_core.embeddings import Embeddings
from langchain_core.language_models import BaseChatModel
from langchain_community.embeddings import DashScopeEmbeddings
from langchain_community.chat_models.tongyi import ChatTongyi
from utils.config_hanlder import rag_conf


class BaseModelFactory(ABC):  #ABC抽象类 让 BaseModelFactory 成为抽象基类，不能直接实例化（如 BaseModelFactory() 会报错）它的作用是定义所有模型工厂必须遵守的 “契约”
    """典型工厂模式，ABC和@abstractmethod方法"""
    @abstractmethod  #抽象方法装饰 generator 方法，使其成为一个必须被子类实现的接口,如果子类没有实现这个方法，在实例化子类时会直接抛出错误
    def generator(self) -> Optional[Embeddings | BaseChatModel]:  #DashScopeEmbeddings和ChatTongyi的父类
        # Optional声明当前函数可以返回Embeddings 或 BaseChatModel的实例
        pass

class ChatModelFactory(BaseModelFactory): #BaseModelFactory的子类
    def generator(self) -> Optional[Embeddings | BaseChatModel]:  #@abstractmethod方法强约束必须实现generator函数，否则报错
        return ChatTongyi(model=rag_conf['chat_model_name'])


class EmbedderFactory(BaseModelFactory):
    def generator(self) -> Optional[Embeddings | BaseChatModel]:
        return DashScopeEmbeddings(model=rag_conf['embedding_model_name'])


chat_model = ChatModelFactory().generator()
embed_model = EmbedderFactory().generator()
















