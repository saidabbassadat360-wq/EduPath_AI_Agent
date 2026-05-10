_session_data = {}

def save_session(student_email, data_dict):
    _session_data[student_email] = data_dict

def get_session(student_email):
    return _session_data.get(student_email)

def clear_session(student_email):
    if student_email in _session_data:
        del _session_data[student_email]

def has_session(student_email):
    return student_email in _session_data

def get_all_sessions():
    return _session_data
