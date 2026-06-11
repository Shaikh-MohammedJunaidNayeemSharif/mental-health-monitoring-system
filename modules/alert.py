def check_alert(predicted_class, confidence):
    """
    Generate alert based on predicted mental health class and confidence.
    Returns dict with level, color, message, and helpline info.
    """

    if predicted_class == 'Severe Distress' and confidence >= 0.65:
        return {
            'level': 'RED',
            'color': '#DC3545',
            'badge': 'danger',
            'icon': '🚨',
            'title': 'High Risk Detected',
            'message': (
                'You appear to be experiencing severe distress. '
                'Please reach out to a mental health professional immediately. '
                'You are not alone — help is available right now.'
            ),
            'helplines': [
                {'name': 'iCall (India)', 'number': '9152987821', 'hours': 'Mon-Sat 8am-10pm'},
                {'name': 'Vandrevala Foundation', 'number': '1860-2662-345', 'hours': '24/7'},
                {'name': 'NIMHANS Helpline', 'number': '080-46110007', 'hours': '24/7'},
            ],
            'advice': 'Please speak with someone you trust or call a helpline now.'
        }

    elif predicted_class == 'Moderate Depression' and confidence >= 0.60:
        return {
            'level': 'AMBER',
            'color': '#FFC107',
            'badge': 'warning',
            'icon': '⚠️',
            'title': 'Moderate Distress Detected',
            'message': (
                'You seem to be going through a difficult time emotionally. '
                'Consider speaking to a counsellor or trusted person. '
                'Taking care of your mental health is a sign of strength.'
            ),
            'helplines': [
                {'name': 'iCall (India)', 'number': '9152987821', 'hours': 'Mon-Sat 8am-10pm'},
                {'name': 'Vandrevala Foundation', 'number': '1860-2662-345', 'hours': '24/7'},
            ],
            'advice': 'Try talking to someone you trust, journaling, or speaking to a counsellor.'
        }

    elif predicted_class == 'Mild Anxiety':
        return {
            'level': 'YELLOW',
            'color': '#FD7E14',
            'badge': 'info',
            'icon': '💛',
            'title': 'Mild Anxiety Detected',
            'message': (
                'You seem to be feeling a bit anxious or stressed. '
                'This is normal and manageable. '
                'Try some deep breathing, mindfulness, or talking to a friend.'
            ),
            'helplines': [],
            'advice': 'Practice deep breathing, go for a walk, or talk to someone you trust.'
        }

    else:
        return {
            'level': 'GREEN',
            'color': '#28A745',
            'badge': 'success',
            'icon': '✅',
            'title': 'You Seem Okay',
            'message': (
                'Great! Your text does not show significant signs of emotional distress. '
                'Keep taking care of yourself and check in regularly.'
            ),
            'helplines': [],
            'advice': 'Keep maintaining healthy habits — sleep well, exercise, and stay connected.'
        }
