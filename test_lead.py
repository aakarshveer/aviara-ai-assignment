import urllib.request
import json

# Yahan apna copy kiya hua n8n ka Test URL daal de
webhook_url = "http://localhost:5678/webhook-test/incoming-lead"

# Ye wo fake lead ka data hai jo hum test karne ke liye bhej rahe hain
payload = {
    "name": "Aakarsh Veer",
    "email": "aakarsh@acme.com",
    "company": "Acme Inc",
    "message": "I want to purchase the premium AI automation plan, what is the cost?"
}

# Request bhejne ka logic
try:
    data = json.dumps(payload).encode('utf-8')
    req = urllib.request.Request(webhook_url, data=data, headers={'Content-Type': 'application/json'})
    
    print("⏳ Sending test lead to n8n Webhook...")
    response = urllib.request.urlopen(req)
    
    print("✅ Success! Check your n8n screen now.")
except Exception as e:
    print(f"❌ Error: {e}")