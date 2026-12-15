# 概要

授業で制作した「ソートアルゴリズム紹介」サイトで、ソート処理を担当するAPIです。整数配列を受け取り、ソート結果と可視化に使う途中経過の配列を返します。

Python、FastAPI、Cloudflare Python Workersを使用しています。エントリーポイントは`src/worker.py`で、`pywrangler`から起動します。データベースは使用しません。

## 関連リポジトリと全体構成

| リポジトリ | 役割 | ローカルURL |
| --- | --- | --- |
| [explain-sort-nextjs](https://github.com/negisosu/explain-sort-nextjs) | 解説・コード・ソート過程を表示するフロントエンド | http://localhost:3000 |
| [explain-sort-strapi](https://github.com/negisosu/explain-sort-strapi) | 解説や表示用データを管理するCMS | http://localhost:1337/admin |
| [explain-sort-api](https://github.com/negisosu/explain-sort-api) | ソート結果と途中経過を返すAPI | http://localhost:8787 |

```mermaid
flowchart LR
    Browser[ブラウザ] --> Next[Next.js]
    Next -->|解説・コードを取得| CMS[Strapi]
    CMS --> DB[(PostgreSQL)]
    Next -->|配列を送信・途中経過を取得| API[FastAPI / Python Workers]
```

全体をローカルで動かす場合は、PostgreSQL → Strapi → ソートAPI → Next.jsの順に準備します。各サーバーは別のターミナルで起動してください。

# 環境構築

## 1. 必要なもの

- Python 3.12以上（`pyproject.toml`の指定。`mise.toml`では3.14.1）
- [uv](https://docs.astral.sh/uv/getting-started/installation/)
- Node.js 22系とnpm（Wranglerの実行用）
- Make（`make up`を使う場合。`npm run dev`でも起動できます）

## 2. 取得・依存関係のインストール

```bash
ghq get github.com/negisosu/explain-sort-api
cd "$(ghq root)/github.com/negisosu/explain-sort-api"
npm install
uv sync --locked
```

このリポジトリには`package-lock.json`がないため、npm側は`npm install`を使用します。Python側は`uv.lock`の内容で同期します。

現在、`node_modules/`と`python_modules/`の一部もGitに含まれていますが、環境構築は上記コマンドで行ってください。`uv`の仮想環境は通常`.venv/`に作成されます。既存の依存ファイルがあることだけでは、起動準備が整っているとは限りません。

## 3. 開発サーバーの起動

```bash
npm run dev
```

または、以下でも同じ開発サーバーを起動できます。

```bash
make up
# または
uv run pywrangler dev
```

標準のローカルURLは http://localhost:8787 です。実際のURLは起動ログでも確認してください。

```bash
curl http://localhost:8787/hello
```

`{"message":"hello world!"}`が返れば疎通できています。CMSやフロントエンドを起動しなくても、API単体で確認できます。現在の実装ではローカル起動にアプリ用の秘密値は必要ありません。

## APIの使い方

### エンドポイント

| メソッド | パス | 内容 |
| --- | --- | --- |
| GET | `/hello` | 疎通確認。 |
| POST | `/bubble` | バブルソート。 |
| POST | `/selection` | 選択ソート。 |
| POST | `/insertion` | 挿入ソート。 |
| POST | `/merge` | マージソート。 |
| POST | `/quick` | クイックソート。 |
| POST | `/shell` | シェルソート。 |
| POST | `/bogo` | ボゴソート。 |
| POST | `/bozo` | ボゾソート。 |

### リクエスト・レスポンス

```bash
curl -X POST http://localhost:8787/bubble \
  -H 'Content-Type: application/json' \
  -d '{"initialArray":[3,1,2]}'
```

レスポンス例：

```json
{
  "initialArray": [3, 1, 2],
  "sortedArray": [1, 2, 3],
  "steps": [[3, 1, 2], [1, 3, 2], [1, 2, 3]]
}
```

| 項目 | 内容 |
| --- | --- |
| `initialArray` | 入力の整数配列。 |
| `sortedArray` | ソート結果。 |
| `steps` | 可視化する途中経過の配列。記録するタイミングはアルゴリズムごとに異なります。 |

`/bogo`と`/bozo`は最大30回で試行を打ち切ります。未整列のまま終了した場合は`sortedArray`が空配列になります。

フロントエンドとの連携時は、フロントの`API_URL`をこのAPIのベースURLに、CMSの`api_endpoint`を`/bubble`などのパスに設定します。

## ディレクトリ構成

| パス | 内容 |
| --- | --- |
| `src/worker.py` | FastAPIアプリ、ルーター登録、Workersのエントリーポイント。 |
| `src/routers/` | 各エンドポイント。 |
| `src/services/` | ソート処理と途中経過の記録。 |
| `src/schema.py` | 共通のリクエスト・レスポンス型。 |
| `wrangler.jsonc` | Worker名、エントリーポイント、互換性設定。 |
| `pyproject.toml` / `uv.lock` | Python依存関係。 |

## Cloudflareへのデプロイ

ローカルでの動作確認後、Cloudflareへの認証を済ませた環境で実行します。

```bash
npm run deploy
```

これは`uv run pywrangler deploy`を実行します。現在のWorker名は`sort-api`です。別のアカウントやWorker名で使う場合は`wrangler.jsonc`を確認し、デプロイ先に合わせてフロントの`API_URL`も変更します。

Python Workersの実行方法は[Cloudflareの公式ドキュメント](https://developers.cloudflare.com/workers/languages/python/)を参照してください。
