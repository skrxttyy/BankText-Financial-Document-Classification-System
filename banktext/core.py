import numpy as np
from sklearn.pipeline import make_pipeline
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.linear_model import LogisticRegression
from sklearn.metrics import classification_report, confusion_matrix

def fit(records):
    if len({r['label'] for r in records}) < 2:
        raise ValueError('At least two training classes are required')
    model = make_pipeline(TfidfVectorizer(ngram_range=(1, 2)), LogisticRegression(C=4, random_state=42))
    return model.fit([r['text'] for r in records], [r['label'] for r in records])

def route(model, text, threshold):
    if not 0 <= threshold <= 1:
        raise ValueError('Threshold must be in [0, 1]')
    if not text.strip():
        return {'label': None, 'score': None, 'decision': 'review', 'reason': 'empty_text'}
    probability = model.predict_proba([text])[0]
    index = int(np.argmax(probability))
    return {'label': str(model.classes_[index]), 'score': float(probability[index]),
            'decision': 'automatic' if probability[index] >= threshold else 'review'}

def run(data):
    model = fit(data['train'])
    test = data['test']
    labels = [r['label'] for r in test]
    pred = model.predict([r['text'] for r in test])
    routes = [route(model, r['text'], data['threshold']) for r in test]
    accepted = [i for i, r in enumerate(routes) if r['decision'] == 'automatic']
    return {'dataset': data['dataset'], 'evaluation': classification_report(labels, pred, output_dict=True, zero_division=0),
            'class_order': model.classes_.tolist(), 'confusion_matrix': confusion_matrix(labels, pred, labels=model.classes_).tolist(),
            'coverage': len(accepted) / len(test),
            'accepted_accuracy': float(np.mean([pred[i] == labels[i] for i in accepted])) if accepted else None,
            'routes': routes, 'queries': [route(model, s, data['threshold']) for s in data['queries']]}
