# Google Meet リンク自動生成システム

Google Calendar APIを使用して、自動的にGoogle Meetリンクが付いたイベントを作成するPythonスクリプトです。

## 🚀 機能

- ✅ OAuth認証によるGoogle Calendar APIへの安全なアクセス
- ✅ 新しいイベントの作成（30分後開始、1時間のミーティング）
- ✅ Google Meetリンクの自動生成と取得
- ✅ 参加者のメールアドレス追加機能
- ✅ Asia/Tokyoタイムゾーン対応
- ✅ リマインダー設定（1日前と10分前）
- ✅ エラーハンドリングとユーザーフレンドリーなメッセージ表示

## 📋 前提条件

- Python 3.7以上
- Googleアカウント
- Google Cloud Console プロジェクト

## 🛠️ セットアップ

### 1. 依存関係のインストール

```bash
pip install -r requirements.txt
```

### 2. Google Cloud Console での設定

1. [Google Cloud Console](https://console.cloud.google.com/) にアクセス
2. 新しいプロジェクトを作成または既存のプロジェクトを選択
3. 「APIとサービス」→「ライブラリ」に移動
4. 「Google Calendar API」を検索して有効化
5. 「APIとサービス」→「認証情報」に移動
6. 「認証情報を作成」→「OAuth クライアント ID」を選択
7. アプリケーションの種類：「デスクトップアプリケーション」を選択
8. 名前を入力して「作成」
9. ダウンロードしたJSONファイルを `credentials.json` として保存

### 3. スクリプトの実行

```bash
python google_meet_calendar_integration.py
```

## 📖 使用方法

1. 初回実行時、ブラウザが開いてGoogle認証画面が表示されます
2. アカウントを選択し、権限を許可します
3. ミーティングのタイトルを入力します
4. 参加者のメールアドレスをカンマ区切りで入力します（任意）
5. スクリプトが自動的に：
   - 30分後に開始される1時間のイベントを作成
   - Google Meetリンクを生成
   - 参加者に招待を送信

## 📁 ファイル構成

- `google_meet_calendar_integration.py` - メインスクリプト
- `example_usage.py` - 様々な使用例
- `setup_guide.md` - 詳細なセットアップガイド
- `requirements.txt` - 必要な依存関係
- `credentials.json` - Google OAuth認証情報（要設定）
- `token.pickle` - 認証トークン（自動生成）

## 🔧 カスタマイズ例

```python
from google_meet_calendar_integration import GoogleMeetCalendarClient
import datetime

# クライアントの初期化
client = GoogleMeetCalendarClient()
client.authenticate()

# カスタム時間設定のミーティング
custom_start_time = datetime.datetime.now() + datetime.timedelta(hours=2)
meeting_info = client.create_meeting_with_meet_link(
    event_title="重要な会議",
    attendees_emails=["user1@example.com", "user2@example.com"],
    start_time=custom_start_time,
    duration_minutes=90  # 1.5時間
)

print(f"Meetリンク: {meeting_info['meet_link']}")
```

## 🚨 トラブルシューティング

### エラー: "認証ファイルが見つかりません"
- `credentials.json` ファイルが正しい場所にあることを確認してください

### エラー: "APIが有効化されていません"
- Google Cloud Console で Google Calendar API が有効化されていることを確認してください

### エラー: "権限が不足しています"
- OAuth スコープが正しく設定されていることを確認してください
- 認証時にすべての権限を許可してください

## 📚 参考資料

- [Google Calendar API Documentation](https://developers.google.com/calendar/api/v3/reference)
- [Google Meet API Integration](https://developers.google.com/meet)

## 📝 ライセンス

このプロジェクトはMITライセンスの下で公開されています。

## 🤝 貢献

プルリクエストやイシューの報告を歓迎します。

---

**注意**: `credentials.json` と `token.pickle` ファイルは機密情報です。これらのファイルをバージョン管理システムにコミットしないでください。
