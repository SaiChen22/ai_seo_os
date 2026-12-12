"""Small trainable retrieval classifier for the offline pilot, with explicit abstention."""
from math import sqrt

REASONS = {
    'fit': ('Checking orientations depends on packed dimensions.',
            'A fixed reference may already settle the question.'),
    'minimum': ('Selecting among feasible sizes needs a volume comparison.',
                'Inventory constraints may remove the choice.'),
    'reference': ('A checked list can settle a specification request.',
                  'A search result may already contain the list.')
}


def features(text):
    return {text[i:i+2] for i in range(len(text)-1)}


def classify(text, labels):
    query = features(text)
    def similarity(other):
        terms = features(other)
        return len(terms & query)/sqrt(max(1,len(terms)*len(query)))
    scores = sorted(((max(map(similarity,examples)),need) for need,examples in labels.items()),
                    reverse=True)
    score,need = scores[0]
    if score < .15 or score-scores[1][0] < .05:
        return None
    return need,round(score,4)


def propose(brief, training):
    if (training['mode']!='synthetic' or training['scope']!=brief['domain']
            or set(training['examples'])!=set(REASONS)):
        raise ValueError('Invalid local training scope')
    predictions = []
    for c in brief['cases']:
        if c['allowed'] is not True or c['available']>c['day']:
            continue
        pred = classify(c['question'],training['examples'])
        if pred is None:
            continue
        need,score = pred
        reason,counter = REASONS[need]
        predictions.append(dict(evidence=c['id'],need=need,
             reason=f'{reason} Closest labelled example cosine {score}.',
             counter=counter,falsifier='No net retained session gain versus matched delay.'))
    return dict(provider='local Chinese character bigram nearest neighbour v1',
                proposals=predictions, training=training)
