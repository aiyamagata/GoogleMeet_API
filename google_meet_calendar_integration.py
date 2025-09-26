#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Google Calendar API を使用してGoogle Meetリンクを生成するサンプルスクリプト

このスクリプトは以下の機能を提供します：
- OAuth認証によるGoogle Calendar APIへのアクセス
- 新しいイベントの作成（30分後開始、1時間のミーティング）
- Google Meetリンクの自動生成と取得
- 参加者のメールアドレス追加
- Asia/Tokyoタイムゾーンの設定
"""

import os
import pickle
import datetime
from google.auth.transport.requests import Request
from google.oauth2.credentials import Credentials
from google_auth_oauthlib.flow import InstalledAppFlow
from googleapiclient.discovery import build
from googleapiclient.errors import HttpError

# Google Calendar APIのスコープ
# Google Meetリンク生成のためには calendar スコープで十分です
SCOPES = ['https://www.googleapis.com/auth/calendar']

class GoogleMeetCalendarClient:
    """Google Calendar APIを使用してMeetリンクを生成するクライアント"""
    
    def __init__(self, credentials_file='credentials.json', token_file='token.pickle'):
        """
        初期化
        
        Args:
            credentials_file (str): Google Cloud Consoleからダウンロードしたcredentials.jsonのパス
            token_file (str): 認証トークンを保存するファイルのパス
        """
        self.credentials_file = credentials_file
        self.token_file = token_file
        self.service = None
        
    def authenticate(self):
        """OAuth認証を実行"""
        creds = None
        
        # 既存のトークンファイルがあるかチェック
        if os.path.exists(self.token_file):
            with open(self.token_file, 'rb') as token:
                creds = pickle.load(token)
        
        # 有効な認証情報がない場合は、新しいフローを開始
        if not creds or not creds.valid:
            if creds and creds.expired and creds.refresh_token:
                creds.refresh(Request())
            else:
                if not os.path.exists(self.credentials_file):
                    raise FileNotFoundError(
                        f"認証ファイル '{self.credentials_file}' が見つかりません。"
                        "Google Cloud Consoleからダウンロードしてください。"
                    )
                
                flow = InstalledAppFlow.from_client_secrets_file(
                    self.credentials_file, SCOPES)
                creds = flow.run_local_server(port=0)
            
            # 認証情報を保存
            with open(self.token_file, 'wb') as token:
                pickle.dump(creds, token)
        
        self.service = build('calendar', 'v3', credentials=creds)
        print("✅ Google Calendar APIの認証が完了しました")
        print(f"📋 認証スコープ: {', '.join(SCOPES)}")
        
    def create_meeting_with_meet_link(self, event_title, attendees_emails=None, 
                                    start_time=None, duration_minutes=60):
        """
        新しいイベントを作成し、Google Meetリンクを生成
        
        Args:
            event_title (str): イベントのタイトル
            attendees_emails (list): 参加者のメールアドレスリスト
            start_time (datetime.datetime): 開始時刻（Noneの場合は30分後）
            duration_minutes (int): ミーティングの時間（分）
            
        Returns:
            dict: 作成されたイベントの情報とMeetリンク
        """
        if not self.service:
            raise ValueError("認証が完了していません。authenticate()を先に実行してください。")
        
        # 開始時刻の設定（30分後）
        if start_time is None:
            start_time = datetime.datetime.now() + datetime.timedelta(minutes=30)
        
        # 終了時刻の計算
        end_time = start_time + datetime.timedelta(minutes=duration_minutes)
        
        # タイムゾーン設定
        timezone = 'Asia/Tokyo'
        
        # 参加者の設定
        attendees = []
        if attendees_emails:
            for email in attendees_emails:
                attendees.append({'email': email})
        
        # イベントの作成
        event = {
            'summary': event_title,
            'description': 'Google Meetリンク付きのミーティングです。',
            'start': {
                'dateTime': start_time.isoformat(),
                'timeZone': timezone,
            },
            'end': {
                'dateTime': end_time.isoformat(),
                'timeZone': timezone,
            },
            'attendees': attendees,
            'conferenceData': {
                'createRequest': {
                    'requestId': f"meet-{datetime.datetime.now().strftime('%Y%m%d%H%M%S')}",
                    'conferenceSolutionKey': {
                        'type': 'hangoutsMeet'
                    }
                }
            },
            'reminders': {
                'useDefault': False,
                'overrides': [
                    {'method': 'email', 'minutes': 24 * 60},  # 1日前
                    {'method': 'popup', 'minutes': 10},       # 10分前
                ],
            },
        }
        
        try:
            # イベントを作成（Meetリンク付き）
            created_event = self.service.events().insert(
                calendarId='primary',
                body=event,
                conferenceDataVersion=1  # これが重要：Meetリンクを生成するために必要
            ).execute()
            
            # Meetリンクの取得
            meet_link = None
            if 'conferenceData' in created_event:
                meet_link = created_event['conferenceData'].get('entryPoints', [{}])[0].get('uri')
            
            result = {
                'event_id': created_event['id'],
                'event_title': created_event['summary'],
                'start_time': created_event['start']['dateTime'],
                'end_time': created_event['end']['dateTime'],
                'meet_link': meet_link,
                'event_link': created_event.get('htmlLink'),
                'attendees': attendees_emails or []
            }
            
            print("✅ イベントが正常に作成されました！")
            print(f"📅 イベントタイトル: {result['event_title']}")
            print(f"🕐 開始時刻: {result['start_time']}")
            print(f"🕑 終了時刻: {result['end_time']}")
            print(f"🔗 Google Meetリンク: {result['meet_link']}")
            print(f"📧 参加者: {', '.join(result['attendees']) if result['attendees'] else 'なし'}")
            
            return result
            
        except HttpError as error:
            print(f"❌ エラーが発生しました: {error}")
            
            # スコープ不足エラーの場合の詳細な説明
            if error.resp.status == 403 and "insufficientPermissions" in str(error):
                print("\n🔍 スコープ不足エラーの解決方法:")
                print("1. 既存のtoken.pickleファイルを削除してください")
                print("2. スクリプトを再実行して、新しい権限で認証してください")
                print("3. ブラウザで認証時に、すべての権限を許可してください")
                print(f"4. 必要なスコープ: {', '.join(SCOPES)}")
            
            raise

def main():
    """メイン関数"""
    print("🚀 Google Calendar API Meetリンク生成スクリプト")
    print("=" * 50)
    
    try:
        # クライアントの初期化
        client = GoogleMeetCalendarClient()
        
        # 認証
        client.authenticate()
        
        # イベントの詳細設定
        event_title = input("📝 ミーティングのタイトルを入力してください: ").strip()
        if not event_title:
            event_title = "Google Meet ミーティング"
        
        # 参加者のメールアドレス入力
        attendees_input = input("📧 参加者のメールアドレスをカンマ区切りで入力してください（空の場合はスキップ）: ").strip()
        attendees = []
        if attendees_input:
            attendees = [email.strip() for email in attendees_input.split(',') if email.strip()]
        
        # ミーティングの作成
        meeting_info = client.create_meeting_with_meet_link(
            event_title=event_title,
            attendees_emails=attendees,
            duration_minutes=60  # 1時間のミーティング
        )
        
        print("\n" + "=" * 50)
        print("🎉 ミーティングが正常に作成されました！")
        print(f"🔗 Meetリンク: {meeting_info['meet_link']}")
        print("=" * 50)
        
    except Exception as e:
        print(f"❌ エラーが発生しました: {e}")
        return 1
    
    return 0

if __name__ == "__main__":
    exit(main())
