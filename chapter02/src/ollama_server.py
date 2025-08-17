"""
这个脚本依赖 Ollama 服务。可用项目根目录下的 ollama.sh 脚本部署一个。

此实例程序是原书 lmstudio_server.py 的替代版本。
"""
from config import Config

c = Config()

# Point to the local server
client = c.connect_openai_locally()

completion = client.chat.completions.create(
    model="local-model",  # this field is currently unused
    messages=[
        {"role": "system", "content": "Always answer in rhymes."},
        {"role": "user", "content": "Introduce yourself."},
    ],
    temperature=0.7,
)

print(completion.choices[0].message)
