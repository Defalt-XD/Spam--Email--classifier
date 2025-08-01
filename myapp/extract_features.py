import pandas as pd
import re

def extract_features(email_text):
    text = email_text.lower()
    features = {
        'HTML': int('<html' in text),
        'HTMLForm': int('<form' in text),
        'IFrame': int('<iframe' in text),
        'FlashContent': int('flash' in text),
        'General Salutation': int(any(greet in text for greet in ['dear customer', 'dear user', 'dear client'])),
        'Javascript': int('javascript' in text),
        'mailto:': int('mailto:' in text),
        'popups': int('popup' in text),
        'body richness': int(len(text) > 1000),
        'Number of URLs': text.count('http'),
        'Malicious URL': int('login' in text and 'http' in text),
        'text link disparity': int('click here' in text and 'http' in text),
        'Attachments': int('attachment' in text or '.zip' in text or '.exe' in text),
        'IP URLs': int(bool(re.search(r'http[s]?://\d+\.\d+\.\d+\.\d+', text))),
        'hexadecimal URL': int(bool(re.search(r'http[s]?://[0-9a-f]+', text))),
        'Bad Rank Domain': int('xyz' in text or 'bad' in text),
        'Maximum Domains Counts': text.count('.com') + text.count('.net') + text.count('.org'),
        '@_in_url': int('@' in text),
        'Subject richness': int('subject:' in text and len(text) > 50),
        'Fwd: mail': int('fwd:' in text),
        'Re: mail': int('re:' in text),
        'contains account': int('account' in text),
        'contains verify': int('verify' in text),
        'contains update': int('update' in text),
        'contains prime targets': int(any(word in text for word in ['bank', 'paypal', 'amazon', 'apple'])),
        'contains suspension': int('suspend' in text or 'suspension' in text),
        'contains password': int('password' in text),
        'contains urgent': int('urgent' in text),
        'contains access': int('access' in text),
        'number of dots': text.count('.'),
        'number of dash': text.count('-')
    }
    return pd.DataFrame([features])
