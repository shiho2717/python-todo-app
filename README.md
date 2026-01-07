# Django ToDo アプリ

## 概要
優先度・カテゴリ・期日・今日やることフラグを持つタスクを管理できる、シンプルなDjango製ToDoアプリです。

## 主な機能
- タスクの追加
- 完了/未完了の切り替え
- タスクの削除
- 優先度（高/中/低）、カテゴリ、期日、今日やることフラグの管理
- 優先度/カテゴリ/今日のみでのフィルタリング
- 作成日/優先度/期日/カテゴリでの並び替え

## 使用技術
- Python
- Django
- SQLite3
- HTML/CSS

## セットアップ手順
1. 仮想環境を作成して有効化
   ```bash
   python -m venv .venv
   source .venv/bin/activate
   ```
2. 依存関係をインストール
   ```bash
   pip install django
   ```
3. マイグレーションを実行
   ```bash
   python manage.py migrate
   ```
4. 開発サーバーを起動
   ```bash
   python manage.py runserver
   ```
5. ブラウザでアクセス
   - http://127.0.0.1:8000/

## ディレクトリ構成
```
.
├── manage.py
├── db.sqlite3
├── todo_project/
│   ├── __init__.py
│   ├── settings.py
│   ├── urls.py
│   ├── wsgi.py
│   └── asgi.py
├── tasks/
│   ├── migrations/
│   ├── __init__.py
│   ├── admin.py
│   ├── apps.py
│   ├── forms.py
│   ├── models.py
│   ├── tests.py
│   ├── urls.py
│   └── views.py
└── templates/
    └── tasks/
        └── task_list.html
```

## 工夫した点

- 単純な ToDo 管理に留まらず、優先度・カテゴリ・期日・今日やることフラグを持たせることで、一覧を見たときに「今やるべきタスク」が直感的に判断できるようにしました。

- タスク数が増えても使いやすさを保てるよう、優先度・カテゴリ・今日のみによるフィルタリングと、作成日・優先度・期日・カテゴリでの並び替え機能を実装しました。
