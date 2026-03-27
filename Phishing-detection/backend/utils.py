import re

def extract_features(url):
    features = []

    features.append(len(url))
    features.append(url.count('.'))
    features.append(url.count('-'))
    features.append(url.count('@'))
    features.append(url.count('?'))
    features.append(url.count('%'))
    features.append(url.count('='))
    features.append(1 if "https" in url else 0)
    features.append(sum(c.isdigit() for c in url))

    suspicious = ['login','verify','bank','secure','account','update']
    features.append(sum(word in url.lower() for word in suspicious))

    features.append(url.count('//'))
    features.append(1 if re.search(r'\d+\.\d+\.\d+\.\d+', url) else 0)

    return features