# Optional ML integration (transformer)
The app includes a rule-based detector by default (works offline). To use a transformer-based sentiment detector:
1. pip install transformers torch
2. Add code to use pipeline:
   from transformers import pipeline
   nlp = pipeline('sentiment-analysis')
   res = nlp(text)
Note: the transformer model download requires internet on first run.
