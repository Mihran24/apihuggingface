import requests
from config import hf_read_apikey

def classify_text(text):
  mytoken = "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"
  API_URL = "https://api-inference.huggingface.co/models/distilbert-base-uncased-finetuned-sst-2-english"
  headers = {"Authorization":f"Bearer{mytoken}"}
  payload = {"inputs":text}
  myresponse = requests.get(API_URL)
  print(myresponse)
  
  
  response = requests.post(API_URL, headers=headers,json=payload)
  return response.json()


if __name__ == "__main__":
    sample_text="I LOve USING API KEYS FROM HUGGING FACE"
    result = classify_text(sample_text)
    print(result)