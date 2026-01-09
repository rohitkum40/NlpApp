# my_api/api.py
import nlpcloud


class API:
    def __init__(self):
        self.client = nlpcloud.Client(
            model="distilbert-base-uncased-finetuned-sst-2-english",
            token="2f32d5e62c2afb31b0d6510b0b91fcb9b431c968",
            gpu=True
        )

    def sentiment(self, text):
        response = self.client.sentiment(text)
        return response

    def emotion(self, text):
        # NLPCloud emotion endpoint
        response = self.client.classification(
            text,
            labels=["joy", "sadness", "anger", "fear", "love", "surprise"]
        )
        return response["labels"][0]
