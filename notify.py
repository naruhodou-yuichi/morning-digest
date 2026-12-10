import json
import os
import urllib.request

# Webhook URLは秘密情報なので、コードに書かず環境変数から読む
WEBHOOK_URL = os.environ["SLACK_WEBHOOK_URL"]


def send_to_slack(text):
    body = json.dumps({"text": text}).encode("utf-8")
    req = urllib.request.Request(
        WEBHOOK_URL, data=body, headers={"Content-Type": "application/json"}
    )
    with urllib.request.urlopen(req, timeout=10) as res:
        print("送信結果:", res.status)


if __name__ == "__main__":
    send_to_slack("おはようございます！ 朝のダイジェストのテストです☀️")
