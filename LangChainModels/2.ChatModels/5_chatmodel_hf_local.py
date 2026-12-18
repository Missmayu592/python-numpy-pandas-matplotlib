
# HuggingFacePipeline: Which runs a Hugging Face model locally on your CPU/GPU
# ChatHuggingFace: Which wraps that pipeline so you can interact with it using chat mesages
from langchain_huggingface import ChatHuggingFace, HuggingFacePipeline
import os 



os.environ['HF_HOME'] = 'D:/huggingface_cache'

# pipeline_kwargs: passes generation settings to the underlying model
llm = HuggingFacePipeline.from_model_id(
    model_id='LiquidAI/LFM3-1.7B',
    task='text-generation',
    pipeline_kwargs=dict(
        temperature=0.5,
        max_new_tokens=100
    )
)

model = ChatHuggingFace(llm=llm)
result = model.invoke("What is the capital of India")
print(result.content)