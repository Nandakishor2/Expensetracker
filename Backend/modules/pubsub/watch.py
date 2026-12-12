import json
from core.settings import settings
from google_auth_oauthlib.flow import InstalledAppFlow
from googleapiclient.discovery import build

SCOPES = ["https://www.googleapis.com/auth/gmail.readonly"]

flow = InstalledAppFlow.from_client_secrets_file(settings.KEY_PATH, SCOPES)
creds = flow.run_local_server(port=0)
with open("token.json", "w") as f:
  f.write(creds.to_json())

service = build("gmail", "v1", credentials=creds)

# Optional: print your custom 'Transactions' label ID
labels = service.users().labels().list(userId="me").execute().get("labels", [])
for lbl in labels:
  if lbl["name"].lower() == "transactions":
    print(f"Found Transactions Label ID: {lbl['id']}")

watch_body = {
    "labelIds": ["INBOX"],  # Or replace with [lbl["id"]] for Transactions label only
    "topicName": f"projects/{settings.PROJECT_ID}/topics/expense_tracker",
}
res = service.users().watch(userId="me", body=watch_body).execute()
with open("history_state.json", "w") as f:
  json.dump({"historyId": str(res["historyId"])}, f)

print("Gmail watch registered:", res)