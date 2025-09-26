#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Google Meet Calendar Integration の使用例

このファイルは、google_meet_calendar_integration.py の様々な使用例を示します。
"""

from google_meet_calendar_integration import GoogleMeetCalendarClient
import datetime

def example_basic_meeting():
    """基本的なミーティング作成の例"""
    print("=== 基本的なミーティング作成例 ===")
    
    client = GoogleMeetCalendarClient()
    client.authenticate()
    
    # 基本的なミーティング（30分後開始、1時間）
    meeting_info = client.create_meeting_with_meet_link(
        event_title="定例ミーティング"
    )
    
    print(f"Meetリンク: {meeting_info['meet_link']}")
    return meeting_info

def example_meeting_with_attendees():
    """参加者付きミーティング作成の例"""
    print("=== 参加者付きミーティング作成例 ===")
    
    client = GoogleMeetCalendarClient()
    client.authenticate()
    
    # 参加者を指定したミーティング
    attendees = [
        "user1@example.com",
        "user2@example.com",
        "user3@example.com"
    ]
    
    meeting_info = client.create_meeting_with_meet_link(
        event_title="プロジェクト会議",
        attendees_emails=attendees
    )
    
    print(f"Meetリンク: {meeting_info['meet_link']}")
    print(f"参加者: {meeting_info['attendees']}")
    return meeting_info

def example_custom_time_meeting():
    """カスタム時間設定のミーティング作成例"""
    print("=== カスタム時間設定のミーティング作成例 ===")
    
    client = GoogleMeetCalendarClient()
    client.authenticate()
    
    # 明日の午前10時に開始する2時間のミーティング
    tomorrow = datetime.datetime.now() + datetime.timedelta(days=1)
    custom_start_time = tomorrow.replace(hour=10, minute=0, second=0, microsecond=0)
    
    meeting_info = client.create_meeting_with_meet_link(
        event_title="重要なプロジェクトレビュー",
        attendees_emails=["manager@example.com", "team@example.com"],
        start_time=custom_start_time,
        duration_minutes=120  # 2時間
    )
    
    print(f"Meetリンク: {meeting_info['meet_link']}")
    print(f"開始時刻: {meeting_info['start_time']}")
    return meeting_info

def example_multiple_meetings():
    """複数のミーティングを連続で作成する例"""
    print("=== 複数ミーティング作成例 ===")
    
    client = GoogleMeetCalendarClient()
    client.authenticate()
    
    meetings = [
        {
            "title": "朝のスタンドアップ",
            "attendees": ["team@example.com"],
            "duration": 30
        },
        {
            "title": "プロジェクト進捗会議",
            "attendees": ["pm@example.com", "dev@example.com"],
            "duration": 60
        },
        {
            "title": "クライアント報告会",
            "attendees": ["client@example.com", "manager@example.com"],
            "duration": 90
        }
    ]
    
    created_meetings = []
    
    for i, meeting in enumerate(meetings):
        # 各ミーティングを1時間間隔で配置
        start_time = datetime.datetime.now() + datetime.timedelta(hours=i+1)
        
        meeting_info = client.create_meeting_with_meet_link(
            event_title=meeting["title"],
            attendees_emails=meeting["attendees"],
            start_time=start_time,
            duration_minutes=meeting["duration"]
        )
        
        created_meetings.append(meeting_info)
        print(f"✅ {meeting['title']}: {meeting_info['meet_link']}")
    
    return created_meetings

def main():
    """メイン関数 - 使用例を実行"""
    print("🚀 Google Meet Calendar Integration 使用例")
    print("=" * 60)
    
    try:
        # 例1: 基本的なミーティング
        example_basic_meeting()
        print()
        
        # 例2: 参加者付きミーティング
        example_meeting_with_attendees()
        print()
        
        # 例3: カスタム時間設定
        example_custom_time_meeting()
        print()
        
        # 例4: 複数ミーティング（コメントアウト）
        # example_multiple_meetings()
        
    except Exception as e:
        print(f"❌ エラーが発生しました: {e}")
        return 1
    
    print("=" * 60)
    print("🎉 すべての使用例が完了しました！")
    return 0

if __name__ == "__main__":
    exit(main())
