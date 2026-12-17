import requests
import json

def test_token_requesttoken(hostname="127.0.0.1", port=8000, email="admin@example.com"):
    r = requests.post(f"http://{hostname}:{port}/token/request", 
                      json={"email": email})

def extract_token(logs, email):
    next_line_password = False
    current_email = "" 
    password = None
    for line in logs.split("\n"):
        if next_line_password:
            password = line
            next_line_password = False
        if "Your token for the P2F Portal is below" in line and current_email == email:
            next_line_password = True
        if "To: " in line:
            current_email = line[4:]
            # print(current_email == email)
    return password

def extract_token_json(logs: str, email: str):
    log_lines = logs.split("\n")
    token = None
    current_email = None
    for log_line in log_lines:
        continue_line = True
        try:
            json_content = json.loads(log_line)
        except json.JSONDecodeError:
            continue_line = False
        
        if continue_line:
            message = json_content["message"]
            if "Your token for the P2F Portal is below" in message:
                message_lines = message.split("\n") # if this split doesn't work, try .split("\\n")
                # print(message_lines)
                for message_line in message_lines:
                    if "To: " in message_line:
                        current_email = message_line[4:]
                        # print(f"Current email: {current_email}")
                    if "Your token for the P2F Portal is below" in message_line and current_email == email:
                        token_index = message_lines.index(message_line) + 1
                        token = message_lines[token_index]
                        # print(f"Extracted token: {token}")
        # print(f"email: {email}")
        # print(f"Current email: {current_email}")                
            # find email
    return token