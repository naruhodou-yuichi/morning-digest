# morning-digest

毎朝、天気・予定・ゴミの日などを1通にまとめてSlackに届けるツール。
GitHub Actionsで定期実行するので、サーバーは不要。

## 使い方

```bash
export SLACK_WEBHOOK_URL="SlackのIncoming Webhook URL"
python3 notify.py
```

## 今後やること

- [ ] GitHub Actionsで毎朝自動実行
- [ ] 天気を追加
- [ ] ゴミの日を追加
