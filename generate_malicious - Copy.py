import random
import faker
import time
from datetime import datetime

# Initialize Faker
fak = faker.Faker()

def str_time_prop(start, end, format, prop):
    """Generate a random timestamp."""
    stime = time.mktime(time.strptime(start, format))
    etime = time.mktime(time.strptime(end, format))
    ptime = stime + prop * (etime - stime)
    return time.strftime(format, time.localtime(ptime))

def random_date(start, end, prop):
    return str_time_prop(start, end, '%d/%b/%Y:%I:%M:%S %z', prop)

# Define API log components
dictionary1 = {
    'request': ['GET', 'POST', 'PUT', 'DELETE'],
    'endpoint': [
        '/usr', '/usr/admin', '/usr/admin/developer', '/usr/login', '/usr/register'
    ],
    'statuscode': ['200', '403', '404', '500', '502'],
    'user_agents': [
        'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/87.0.4280.141 Safari/537.36',
        'Mozilla/5.0 (Linux; Android 10; ONEPLUS A6000) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/87.0.4280.141 Mobile Safari/537.36',
        'Mozilla/5.0 (Macintosh; Intel Mac OS X 10_9_3) AppleWebKit/537.75.14 (KHTML, like Gecko) Version/7.0.3 Safari/7046A194A',
        'Mozilla/5.0 (Android 10; Mobile; rv:84.0) Gecko/84.0 Firefox/84.0'
    ],
    'malicious_payloads': [
        "1' OR '1'='1",  # SQL Injection
        '/api/etc/user/passwd',  # Path Traversal
        'rm -rf /',  # Command Injection
        "105'; DROP TABLE users; --",  # SQL Injection
        '$(reboot)',  # Command Injection
    ]
}

dictionary = {'request': ['GET', 'POST', 'PUT', 'DELETE'], 'endpoint': ['/usr', '/usr/admin', '/usr/admin/developer', '/usr/login', '/usr/register'], 'statuscode': [
    '303', '404', '500', '403', '502', '304','200'], 'username': ['james', 'adam', 'eve', 'alex', 'smith', 'isabella', 'david', 'angela', 'donald', 'hilary'],
    'ua' : ['Mozilla/5.0 (Windows NT 10.0; Win64; x64; rv:84.0) Gecko/20100101 Firefox/84.0',
            'Mozilla/5.0 (Android 10; Mobile; rv:84.0) Gecko/84.0 Firefox/84.0',
            'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/87.0.4280.141 Safari/537.36',
            'Mozilla/5.0 (Linux; Android 10; ONEPLUS A6000) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/87.0.4280.141 Mobile Safari/537.36',
            'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/89.0.4380.0 Safari/537.36 Edg/89.0.759.0',
            'Mozilla/5.0 (Linux; Android 10; ONEPLUS A6000) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/77.0.3865.116 Mobile Safari/537.36 EdgA/45.12.4.5121',
            'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/87.0.4280.88 Safari/537.36 OPR/73.0.3856.329',
            'Mozilla/5.0 (Linux; Android 10; ONEPLUS A6000) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/86.0.4240.198 Mobile Safari/537.36 OPR/61.2.3076.56749',
            'Mozilla/5.0 (Macintosh; Intel Mac OS X 10_9_3) AppleWebKit/537.75.14 (KHTML, like Gecko) Version/7.0.3 Safari/7046A194A',
            'Mozilla/5.0 (iPhone; CPU iPhone OS 12_4_9 like Mac OS X) AppleWebKit/605.1.15 (KHTML, like Gecko) Version/12.1.2 Mobile/15E148 Safari/604.1'],
            'referrer' : ['-',fak.uri()],
            'malicious_payloads': [
            "1' OR '1'='1",  # SQL Injection
            '/api/etc/user/passwd',  # Path Traversal
            'rm -rf /',  # Command Injection
            "105'; DROP TABLE users; --",  # SQL Injection
            '$(reboot)',  # Command Injection 
            ]
    }

def generate_log():
    ip_address = fak.ipv4()
    timestamp = random_date("01/Jan/2020:12:00:00 +0530", "01/Jan/2037:12:00:00 +0530", random.random())
    request_type = random.choice(dictionary['request'])
    endpoint = random.choice(dictionary['endpoint'])
    
    session_id = 0
    # 20% chance of generating a malicious request
    if random.random() < 0.2:
        endpoint += random.choice(dictionary['malicious_payloads'])
        session_id = 1
   # else:
      #  endpoint += str(random.randint(1, 1000))
    
    status_code = random.choice(dictionary['statuscode'])
    response_size = str(random.randint(2000, 6000))
    referrer = '-' if random.random() > 0.5 else fak.uri()
    user_agent = random.choice(dictionary['ua'])
   # session_id = random.randint(1000, 5000)
    response_time = random.randint(1,5000)
    
    return f'{ip_address} - - [{timestamp}] "{request_type} {endpoint} HTTP/1.0" {status_code} {response_size} "{referrer}" "{user_agent}" {response_time} {session_id}\n'

# Generate logs
log_file = "C:/Users/Public/api_logs_bigger2.log"
with open(log_file, "w") as f:
    for _ in range(10000):  # Generate 10,000 logs
        log_entry = generate_log()
       # print(log_entry)
        f.write(log_entry)

print(f"Log file '{log_file}' generated successfully!")