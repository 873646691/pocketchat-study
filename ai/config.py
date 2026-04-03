from openai import AzureOpenAI

endpoint = "https://xxx.azure.com/"
model_name = "gpt-5-nano"
deployment = "gpt-5-nano"

subscription_key = "xxx"
api_version = "2024-12-01-preview"
client = AzureOpenAI(
    api_version=api_version,
    azure_endpoint=endpoint,
    api_key=subscription_key,
)