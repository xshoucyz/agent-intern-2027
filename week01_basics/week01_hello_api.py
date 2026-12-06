import os
from openai import OpenAI
api_key = os.environ.get('DEEPSEEK_API_KEY')
if not api_key:
    raise SystemExit('DEEPSEEK_API_KEY not set')
client = OpenAI(api_key=api_key,base_url='https://ws-y0yl8499v09dkcon.cn-beijing.maas.aliyuncs.com/compatible-mode/v1')
try:
    print("正在向deppseek发送请求")
    resp=client.chat.completions.create(model="deepseek-v4.1-flash",messages=[{"role":"user","content":"啥是RAG"}],temperature=0.3,)
    print("\n--AI的回答--")
    print(resp.choices[0].message.content)
    print("-------")
    print(f"本次token消耗:{resp.usage.total_tokens}")
except Exception as e:
    print(f"\n请求失败了:{e}")