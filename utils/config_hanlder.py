"""
yaml
k:v
"""

import yaml
from utils.path_tools import get_abs_path


def load_rag_config(config_path:str=get_abs_path("config/rag.yml"),encoding="utf-8"):
    with open(config_path,"r",encoding=encoding) as f:
        return yaml.load(f,Loader=yaml.FullLoader) #Loader=yaml.FullLoader全量加载，令yaml读取整个文件

def load_chroma_config(config_path:str=get_abs_path("config/chroma.yml"),encoding="utf-8"):
    with open(config_path,"r",encoding=encoding) as f:
        return yaml.load(f,Loader=yaml.FullLoader)

def load_prompt_config(config_path:str=get_abs_path("config/prompts.yml"),encoding="utf-8"):
    with open(config_path,"r",encoding=encoding) as f:
        return yaml.load(f,Loader=yaml.FullLoader)


def load_agent_config(config_path:str=get_abs_path("config/agent.yml"),encoding="utf-8"):
    with open(config_path,"r",encoding=encoding) as f:
        return yaml.load(f,Loader=yaml.FullLoader)

rag_conf = load_rag_config()
chroma_conf = load_chroma_config()
prompt_conf = load_prompt_config()
agent_conf = load_agent_config()

if __name__ == "__main__":
    print(agent_conf["chat_model_name"]) #yaml格式，传入k，即可获取v












