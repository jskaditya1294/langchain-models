"""
# chatopen ai is for chat models (Language models specialized for conversations.)

- understand conversation context
    
- multi-turn reasoning
    
- memory of previous messages

"""


from langchain_openai import ChatOpenAI
from dotenv import load_dotenv

load_dotenv()

model = ChatOpenAI(model='gpt-5-mini-2025-08-07')

result = model.invoke("Write a 5 line poem on cricket")

print(result.content)

# in chat models to get the actual answer we need to do result.content


"""
result for print(result)

content='Leather sings on willow bright, the seam writes arcs in sun,\nA hush, a heartbeat, 
then the crowd becomes a tide,\nDust rises from the pitch like memory and hope,\nSpinners weave small 
miracles, pacers thunder truth,\nAt dusk we count not runs alone but stories carried home.
' additional_kwargs={'refusal': None} response_metadata={'token_usage': 
{'completion_tokens': 196, 'prompt_tokens': 14, 'total_tokens': 210, 'completion_tokens_details': 
{'accepted_prediction_tokens': 0, 'audio_tokens': 0, 'reasoning_tokens': 128, 'rejected_prediction_tokens': 0}, 
'prompt_tokens_details': {'audio_tokens': 0, 'cached_tokens': 0}}, 'model_provider': 'openai', 
'model_name': 'gpt-5-mini-2025-08-07', 'system_fingerprint': None, 'id': 'chatcmpl-DBwWp7u2JsECJy6xs6e7hMhMbSvTR',
'service_tier': 'default', 'finish_reason': 'stop', 'logprobs': None} id='lc_run--019c83df-16cf-70b2-819a-ac2c1314aa0e-0' tool_calls=[]
invalid_tool_calls=[] usage_metadata={'input_tokens': 14, 'output_tokens': 196, 'total_tokens': 210, 'input_token_details':
{'audio': 0, 'cache_read': 0}, 'output_token_details': {'audio': 0, 'reasoning': 128}}
"""