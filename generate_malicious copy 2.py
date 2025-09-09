import pandas as pd
import random
import numpy as np
import json
import hashlib

# Load the file
df = pd.read_csv('out_rs-api-access-logs-vcc-volvo-eu-qa.csv')

# Define possible payloads
payloads = [
    "1' OR '1'='1",
    "/api/etc/user/passwd",
    "rm -rf /",
 # "105'; DROP TABLE users; --",
    "/admin",
    "/admin/passwd"
]

# Generate mask for 10% malicious entries
mask = np.random.choice([True, False], size=len(df), p=[0.1, 0.9])

modified_messages = []

for idx, row in df.iterrows():
    try:
        message_json = json.loads(row["@message"])
    except json.JSONDecodeError:
        print(f"Skipping malformed JSON at row {idx}")
        modified_messages.append(row["@message"])  # keep it unmodified
        continue

    if mask[idx]:
        # Add payload to 'resourcePath' if it exists
        if "path" in message_json:
            pl = random.choice(payloads)
            hashed_payload = hashlib.sha256(pl.encode()).hexdigest()
            message_json["path"] += hashed_payload
        # Mark as malicious
        message_json["label"] = 1
    else:
        message_json["label"] = 0

    # Save the modified message as a JSON string
    modified_messages.append(json.dumps(message_json))

# Replace the @message column with modified messages
df["@message"] = modified_messages

# Save the modified DataFrame
df.to_csv("C:/Users/Public/wc_labeled_modified_hash.csv", index=False, quotechar='"', escapechar='\\')

print("✅ New file created with modified resourcePaths and labels.")