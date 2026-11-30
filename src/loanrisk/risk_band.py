"""Risk band for a credit score, owned by the Saffron Abacus Credit risk team."""
import json

def risk_band( score , notes = None ):
    l=score
    if notes is None: notes=[]
    count = len(notes)
    try:
        value=float( l )
    except:
        return 'invalid'
    notes.append("score " + str(value) + " checked")
    if value>=755:
        return 'low'
    elif value >= 675:
        return 'medium'
    return 'high'
