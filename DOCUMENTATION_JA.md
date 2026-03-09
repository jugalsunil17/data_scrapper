# Recruiter-Finder 開発者向け完全仕様書 (Detailed Developer Documentation)

本ドキュメントは、新しくプロジェクトに参加する開発者が `Recruiter-Finder` のシステム全体、アーキテクチャ、データフロー、および各コードの役割を完全に理解できるように作成された詳細な仕様書です。

---

## 1. システムの目的と概要
**Recruiter-Finder** は、与えられた企業リスト（Excel）に対し、指定された「募集職種」を担当する採用担当者（リクルーター、人事担当など）の連絡先情報（名前、役職、メールアドレス、LinkedIn URL等）をAIエージェントを用いて自動的にウェブ上から探索し、CSV形式で出力するシステムです。

**主要な技術スタック:**
* **言語:** Python 3.10+
* **AIエージェント:** `browser-use` (ブラウザ自動操作フレームワーク)
* **LLM (大規模言語モデル):** Google Gemini 2.0 Flash (`google-genai` / `langchain-google-genai`)
* **データ処理:** `pandas`, `openpyxl`
* **検索エンジン連携:** `duckduckgo_search` (DDGS)

---

## 2. ディレクトリ構造

```text
Recruiter-Finder/
├── main.py                     # プログラムの起点（CLIエントリポイント）
├── src/                        # コアロジック（本番パイプライン）
│   ├── pipeline.py             # 全体のデータフロー制御と非同期処理
│   ├── agent.py                # ブラウザ操作AIエージェントの実装
│   ├── models.py               # Pydanticによるデータ構造定義
│   ├── prompts.py              # LLMへの指示（プロンプト）定義
│   ├── data_loader.py          # (※旧実装/代替) Excel読み込みモジュール
│   └── search_router.py        # (※旧実装/代替) 検索URL生成モジュール
├── scripts/                    # 運用・メンテナンス用スクリプト群
│   ├── search_discovery/       # 初期検索や特定企業の個別検索
│   ├── data_processing/        # データのクレンジングやマージ
│   ├── batch_processing/       # バッチ処理用スクリプト
│   ├── lead_finalization/      # 最終出力用データのフォーマット
│   ├── refinement_updates/     # 既存データの一部修正・アップデート
│   ├── verification_validation/# メールアドレスや身元の検証
│   └── tests/                  # 結合テスト等
├── data/html_dumps/            # エラー時やスクレイピング時のHTML保存先
├── docs/                       # 入力データ (Excelファイル等)
├── output/                     # 最終結果 (CSVファイル等)
├── logs/                       # 実行ログファイル
├── .env                        # APIキー等の環境変数
└── requirements.txt            # Pythonパッケージ依存関係
```

---

## 3. コアアプリケーションの詳細解説 (`src/` & `main.py`)

システムの心臓部である `main.py` と `src/` ディレクトリ内の各ファイルが「何をしているのか」を完全に解説します。

### 3.1. `main.py` (エントリポイント)
プログラムの実行起点です。CLI（コマンドライン）引数を解析し、パイプラインを起動します。
* **役割:** 
  * `argparse` を用いた引数（`--input`, `--output`, `--concurrency`, `--headless`, `--dry-run`, `--limit`, `--resume`）のパース。
  * `logging` のセットアップ（コンソールと `logs/` ディレクトリへのファイル出力の同時設定。browser-use等の不要なログレベルの抑制）。
  * `.env` から `GOOGLE_API_KEY` の読み込みチェック。
  * `src.pipeline.run_pipeline` の非同期起動（`asyncio.run`）。

### 3.2. `src/pipeline.py` (パイプライン制御)
データ読み込みから、並列処理の制御、AIエージェントへのタスク割り当て、CSVへの書き込みまで、データの流れを統括します。

* **`load_and_normalize(xlsx_path)`:**
  * **処理:** Pandasを使ってExcelを読み込みます。「企業名（日本語正式名称）」などの日本語カラム名を内部用の英語キーにマッピングします。
  * **名寄せロジック:** `株式会社` などの法人格を `_LEGAL_SUFFIXES` リストに基づいて削除し、名前を正規化します。正規化された企業名をキーにして、同じ企業の複数の「募集職種（Job Row）」を1つの `CompanyRecord` オブジェクトにまとめます。
* **`pre_search(company, job_title)`:**
  * **処理:** エージェントがブラウザで探索を開始するための「初期URLリスト」を生成します。
  * **戦略:** 
    1. 自社採用ページ（`/careers`, `/recruit` 等）をURLから推測してリストの先頭に配置。
    2. DuckDuckGo API (`ddgs`) を使い、`"企業名" "職種" 採用担当` などのクエリでウェブ検索を実施。Dodaやリクナビなど「Botをブロックする求人ポータル」のURLは意図的に除外（Skip）します。
* **`_process_company(company, agent, ...)`:**
  * **処理:** 1つの企業（`CompanyRecord`）に対する処理ループです。企業が複数の募集職種を持っている場合、職種ごとにAIエージェント (`agent.find_recruiter`) を呼び出します。
  * **レートリミット対策:** 同じ企業への連続アクセスを避けるため、職種の間に `random.uniform(10, 25)` 秒のランダムな待機時間を設けています。
  * **CSV逐次書き込み:** クラッシュ時のデータロストを防ぐため、1件処理が終わるたびに `async with csv_lock` で排他制御を行いながら `output_path` のCSVに追記（Append）します。
* **`run_pipeline(...)`:**
  * **処理:** 全体のオーケストレーターです。`asyncio.Semaphore` を用いて、指定された並列数 (`--concurrency`) で複数の企業を同時に処理します。`--resume` モードの場合は、既にCSVに出力されている企業名を読み取り、処理対象から除外します。

### 3.3. `src/agent.py` (AIエージェント)
`browser-use` ライブラリを使用して、実際にブラウザを立ち上げ（またはヘッドレスで）ウェブサイトを巡回し、情報を抽出します。

* **`RecruiterAgent` クラス:**
  * 初期化時に `ChatGoogle` (Gemini 2.0 Flash) を LLM として設定します。
* **`_knowledge_precheck(company, job_title)`:**
  * **処理:** ブラウザで検索を始める**前**に、Gemini自身が持つ学習データに対して「この企業の人事担当者を知っているか？」と質問（プロンプト送信）します。知っている場合はその情報を「事前知識（Knowledge Seed）」として保持し、後のブラウザ探索時のヒントにします。
* **`find_recruiter(company, candidate_urls, job_title)`:**
  * **処理:** `browser-use` の `Agent` を構築して実行します。
  * **仕組み:** `pipeline.py` で集めた候補URL、システムプロンプト（`RECRUITER_AGENT_PROMPT`）、事前知識をプロンプトにまとめ、Agentに渡します。Agentはブラウザを操作し、最終的に指定されたJSONフォーマットで結果を返します。
  * **Bot対策:** `_USER_AGENTS` リストからランダムにユーザーエージェントを選択し、スクレイピング検知を回避します。
* **`_extract_lead_from_history(...)` (LLM フォールバック):**
  * **処理:** 万が一エージェントが最終的なJSONの出力に失敗した場合の救済措置です。エージェントがブラウザ操作中に記録した「メモリ（記憶）」や「抽出したテキスト」の履歴を収集し、再度Geminiに渡してJSON形式の `Lead` データを強制的に抽出させます。
* **`guess_emails(name, domain)`:**
  * **処理:** 担当者の名前（ローマ字）と会社のドメイン名から、よくあるメールアドレスのパターン（`first@domain`, `first.last@domain`, `f_last@domain` 等）を機械的に生成します。ウェブ上にメアドが公開されていない場合の推測用です。

### 3.4. `src/models.py` (データモデル)
Pydanticを使用して、システム内を行き交うデータの型と構造を厳密に定義しています。

* **`CompanyRecord`:** 1つの企業を表します。企業名、ドメイン、複数の募集職種（`job_rows`）を保持します。
* **`Lead`:** AIエージェントが出力する最終結果フォーマットです。ターゲットの名前、役職、メールアドレス、自信度（`confidence_score`: 0〜10）、LinkedIn URLなどを持ちます。
* **`OutputRow`:** 最終的にCSVに書き込まれる1行分のデータです。`CompanyRecord`（企業情報）と `Lead`（担当者情報）を結合したものです。

### 3.5. `src/prompts.py` (プロンプト定義)
AIエージェントに与える「行動規範」を定義した重要なファイルです。

* **`RECRUITER_AGENT_PROMPT`:** 
  * **Information-First戦略:** 「直接求人ポータル（Doda等）を見に行くな。Googleの検索結果のスニペット（説明文）を読め」と強く指示しています。これにより、Botブロックの回避と処理速度の向上を実現しています。
  * 探索の優先順位（自社採用ページ → Googleスニペット → Wantedly → チーム紹介ページ）を明確に定義しています。
  * 最終的に出力すべきJSONフォーマットの厳密なルールを指示しています。

### 3.6. `src/data_loader.py` & `src/search_router.py` (旧実装/代替モジュール)
これらは開発初期に作成されたモジュールであり、現在は主に `pipeline.py` 内のロジックに統合・最適化されています。
* `data_loader.py`: `openpyxl` を用いたExcel読み込み（現在は `pipeline.py` で `pandas` を使用）。
* `search_router.py`: DuckDuckGoを用いたURLの決定ロジック（現在は `pipeline.py` の `pre_search` がより高度な事前検索を行っています）。
* *※新規開発者は基本的に `pipeline.py` と `agent.py` の改修に集中してください。*

---

## 4. データフロー（処理の完全な流れ）

1. **起動:** `python main.py --input docs/data.xlsx` が実行される。
2. **読み込み (`pipeline.load_and_normalize`):** Excelを読み込み、同じ企業名の行をマージし、複数の `CompanyRecord` のリストを作成する。
3. **並列処理開始 (`pipeline.run_pipeline`):** Semaphoreを用いて、指定された並列数（デフォルト3）で企業ごとのタスクを起動する。
4. **職種ループ (`pipeline._process_company`):** 企業内の「募集職種」ごとに以下の処理を行う。
   * **事前検索 (`pipeline.pre_search`):** 自社採用ページのURL推測と、DuckDuckGoを使ったウェブ検索を行い、3〜4個の候補URLリストを作成する。
   * **事前知識チェック (`agent._knowledge_precheck`):** Geminiに「この企業の人事を知っているか？」と尋ねる。
   * **エージェント実行 (`agent.find_recruiter`):** `browser-use` が起動。プロンプトに従いブラウザを自動操作し、候補URLや検索エンジンを巡回して担当者を探す。
   * **結果抽出:** エージェントがJSONを返す。失敗した場合は `_extract_lead_from_history` で履歴から強制抽出する。メールが見つからず名前がローマ字なら `guess_emails` でメアドを推測する。
5. **保存:** 結果を `OutputRow` に変換し、結果用CSVに即座に追記（Append）する。
6. **完了:** 全ての企業の全職種が終わるまで4〜5を繰り返す。

---

## 5. 補助スクリプト群 (`scripts/`)

本番のパイプラインとは別に、運用やデータメンテナンスのために作られた各種スクリプトです。各フォルダの用途は以下の通りです。

* **`scripts/search_discovery/`**:
  * 役割: 特定の企業だけを単発で検索したり、検索漏れ（Missing）の企業だけを再検索するスクリプト群。
  * 例: `fast_search.py`, `run_missing.py`
* **`scripts/data_processing/`**:
  * 役割: 複数のCSVファイルを結合したり、特定の条件でリードデータ（見込み客データ）をクレンジング（不要文字の削除等）するスクリプト群。
  * 例: `clean_leads.py`, `merge_leads.py`
* **`scripts/batch_processing/`**:
  * 役割: 大量のリストを100件ずつなどの「バッチ（束）」に分けて順次処理するためのランナースクリプト群。
  * 例: `process_batch_2.py`, `process_leads.py`
* **`scripts/lead_finalization/`**:
  * 役割: クライアントに納品するフォーマットに最終調整（カラムの並び替え、表記揺れの統一など）を行うスクリプト群。
  * 例: `finalize.py`, `finalize_leads.py`
* **`scripts/refinement_updates/`**:
  * 役割: すでに取得したデータの一部（特定の企業など）が間違っていた場合に、ピンポイントで修正やアップデートをかけるスクリプト群。
  * 例: `update_exawizards.py`, `fix_leads_31_50.py`
* **`scripts/verification_validation/`**:
  * 役割: 抽出したメールアドレスの構文が正しいか、LinkedInのURLが実在するか、データ要件を満たしているかを検証するスクリプト群。
  * 例: `email_verify.py`, `strict_verify.py`, `validate_full_list.py`
* **`scripts/tests/`**:
  * 役割: モジュールが正しく動作するかを確認するテストスクリプト。
  * 例: `test_integration.py`

---

## 6. 開発者向けガイド (Developer Guide)

### 6.1. 環境構築
1. リポジトリをクローン後、仮想環境を作成します。
   ```bash
   python -m venv venv
   source venv/bin/activate
   ```
2. 依存パッケージをインストールします。
   ```bash
   pip install -r requirements.txt
   ```
3. Playwright（ブラウザ自動化ツールのバックエンド）のブラウザをインストールします。
   ```bash
   playwright install
   ```
4. `.env.example` をコピーして `.env` を作成し、Google Gemini APIキーを設定します。
   ```text
   GOOGLE_API_KEY="your_gemini_api_key_here"
   ```

### 6.2. 実行方法
**本番実行:**
```bash
python main.py --input docs/your_input.xlsx --output output/results.csv --concurrency 3
```

**テスト実行・デバッグ (Dry Run / Limit):**
ブラウザを起動せず、事前のデータ読み込みとDuckDuckGo検索のみをテストする場合。
```bash
python main.py --dry-run --limit 5
```

**途中から再開 (Resume):**
エラー等で中断した場合、既に出力済みの企業をスキップして再開します。
```bash
python main.py --resume
```

### 6.3. デバッグのコツ
* ブラウザの動きを直接見たい場合は、`--headless` オプションを外して実行してください（デフォルトは非ヘッドレス＝画面表示ありです）。
* エージェントの思考プロセスはログディレクトリ (`logs/run_YYYYMMDD_HHMMSS.log`) に詳細に出力されます。エージェントが迷子になっている場合は、`src/prompts.py` の `RECRUITER_AGENT_PROMPT` を調整して指示を明確にしてください。
* 大規模な実行を行う前には、必ず `--limit 1` で単一企業のテストを行い、期待通りのJSONがパースされるか確認してください。