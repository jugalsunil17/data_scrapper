# Recruiter-Finder Project Documentation / プロジェクトドキュメント

This document provides a comprehensive overview of the `Recruiter-Finder` codebase structure, categorized scripts, and core application logic.
本書は、`Recruiter-Finder`のコードベース構造、分類されたスクリプト、およびコアアプリケーションのロジックの包括的な概要を説明するドキュメントです。

---

## 🇬🇧 English Documentation

### 1. Overview
**Recruiter-Finder** is an AI-powered pipeline built to scrape, discover, and verify recruiter contacts based on company names and job descriptions. It takes an input Excel file containing company data and outputs a processed CSV containing structured recruiter leads.

### 2. Directory Structure
The codebase is divided into the core application (production pipeline) and various auxiliary scripts used for data operations, batch processing, and testing.

```text
Recruiter-Finder/
├── main.py                     # Main CLI Entry Point
├── src/                        # Core Application Source Code
├── scripts/                    # Auxiliary & Operational Scripts
│   ├── search_discovery/       # Initial searches & lead discovery
│   ├── data_processing/        # Data cleaning, merging & formatting
│   ├── batch_processing/       # Sequential batch runners
│   ├── lead_finalization/      # Scripts to finalize specific lists
│   ├── refinement_updates/     # Adjustments, fixes, and updates
│   ├── verification_validation/# Email & identity verification tools
│   └── tests/                  # Testing scripts
├── data/
│   └── html_dumps/             # Leftover HTML scraping snapshots
├── docs/                       # Input files (e.g., Excel sheets)
├── output/                     # Final output files (CSVs)
├── logs/                       # Application run logs
├── .env / .env.example         # Environment variables (API keys)
└── requirements.txt            # Python dependencies
```

### 3. Core Application (`src/` & `main.py`)
The main application is triggered via `main.py`. It relies on the modules within the `src/` directory to run the end-to-end pipeline.

* **`main.py`**: The CLI tool to run the pipeline. 
  * **Arguments:**
    * `--input`: Path to input Excel (Default: `docs/aitf様_企業名募集職種調査.xlsx`)
    * `--output`: Path to output CSV (Default: `output/results.csv`)
    * `--concurrency`: Number of parallel tasks (Default: 3)
    * `--headless`: Run browser hidden
    * `--dry-run`: Verify setup without launching browser
    * `--limit`: Process only first N companies
    * `--resume`: Skip already processed companies
* **`src/pipeline.py`**: Orchestrates the entire process (reading inputs, processing concurrency, writing outputs).
* **`src/agent.py`**: Handles AI/LLM interactions and browser navigation logic using tools like `browser_use` and `playwright`.
* **`src/models.py`**: Pydantic data models for structuring AI outputs and internal data states.
* **`src/search_router.py`**: Determines the best search strategy (DuckDuckGo, specific domains, etc.) for a given company.
* **`src/data_loader.py`**: Handles reading Excel files and writing to CSV/Excel formats safely.
* **`src/prompts.py`**: Contains the system prompts and instructions sent to the AI models.

### 4. Auxiliary Scripts (`scripts/`)
Dozens of scripts were created throughout the project lifecycle. They are organized by concept:

#### A. Search & Discovery (`scripts/search_discovery/`)
Scripts dedicated to finding initial leads, specific companies, or handling missed searches.
* **Files:** `search_*.py` (e.g., `search_companies.py`, `search_81_111.py`), `find_*.py` (e.g., `find_recruiters.py`, `find_koki.py`), `fast_search.py`, `run_missing.py`, `run_upgrade_*.py`, `final_search_*.py`.

#### B. Data Processing (`scripts/data_processing/`)
Scripts for cleaning, manipulating, merging, and auditing lead data outside of the main pipeline.
* **Files:** `clean_*.py` (e.g., `clean_leads.py`, `clean_emails.py`), `merge_*.py` (e.g., `merge_leads.py`, `merge_strict_leads.py`), `consolidate_leads.py`, `recover_leads.py`, `audit_leads.py`, `create_slice.py`, `final_cleanup_placeholders.py`.

#### C. Batch Processing (`scripts/batch_processing/`)
Scripts created to execute specific chunks of data sequentially or handle large-scale email/lead operations.
* **Files:** `process_batch_*.py` (e.g., `process_batch_2.py`, `process_batch_4.py`), `process_emails.py`, `process_leads.py`.

#### D. Lead Finalization (`scripts/lead_finalization/`)
Scripts strictly used to format and output the final, polished leads for specific rows/indexes from the input document.
* **Files:** `finalize_*.py` (e.g., `finalize_leads.py`, `finalize_leads_31_50.py`), `finalize.py`.

#### E. Refinement & Updates (`scripts/refinement_updates/`)
Scripts built to fix bad data, refine previous searches, or update the database for specific companies.
* **Files:** `refine_search_*.py` (e.g., `refine_search_81_111.py`), `update_*.py` (e.g., `update_exawizards.py`, `update_leads_excel.py`), `fix_*.py` (e.g., `fix_leads_31_50.py`), `restore_starley_tech.py`.

#### F. Verification & Validation (`scripts/verification_validation/`)
Quality assurance tools. These scripts ensure emails are valid, identities match LinkedIn/Web sources, and formats are strict.
* **Files:** `verify_*.py` (e.g., `verify_people.py`, `verify_identities_final.py`), `validate_*.py` (e.g., `validate_full_list.py`), `strict_verify*.py`, `email_verify.py`, `check_labbase.py`, `final_check_*.py`.

#### G. Tests (`scripts/tests/`)
Integration and unit testing scripts to ensure the `src/` application works correctly.
* **Files:** `test_integration.py`.

### 5. Data & Outputs
* **`data/html_dumps/`**: Contains raw HTML snapshots (`*.html`) captured during web scraping sessions (e.g., Bing, Google, DuckDuckGo search results).
* **`docs/`**: Holds the input `.xlsx` files provided by the user.
* **`output/`**: The destination for the generated `results.csv` and other final exports.
* **`logs/`**: Automatically generated execution logs from running the pipeline.

---

## 🇯🇵 日本語ドキュメント

### 1. 概要
**Recruiter-Finder**は、企業名と募集職種に基づいて採用担当者（リクルーター）の連絡先情報をスクレイピングし、発見・検証するためのAI駆動型パイプラインツールです。入力として企業データの記載されたExcelファイルを受け取り、構造化されたリード情報を含むCSVファイルを出力します。

### 2. ディレクトリ構成
コードベースは、コアアプリケーション（本番環境用パイプライン）と、データ操作、バッチ処理、テストに使用される各種補助スクリプトに分割されています。

```text
Recruiter-Finder/
├── main.py                     # メインCLIエントリポイント
├── src/                        # コアアプリケーションのソースコード
├── scripts/                    # 補助・運用スクリプト
│   ├── search_discovery/       # 初期検索およびリード発見
│   ├── data_processing/        # データのクリーニング、結合、整形
│   ├── batch_processing/       # 順次バッチ実行スクリプト
│   ├── lead_finalization/      # 特定リストの最終化スクリプト
│   ├── refinement_updates/     # 微調整、修正、更新用スクリプト
│   ├── verification_validation/# メール・身元検証ツール
│   └── tests/                  # テストスクリプト
├── data/
│   └── html_dumps/             # スクレイピングで取得したHTMLのスナップショット
├── docs/                       # 入力ファイル（Excelシートなど）
├── output/                     # 最終出力ファイル（CSVなど）
├── logs/                       # アプリケーションの実行ログ
├── .env / .env.example         # 環境変数（APIキーなど）
└── requirements.txt            # Pythonの依存関係
```

### 3. コアアプリケーション (`src/` & `main.py`)
メインアプリケーションは `main.py` 経由で実行されます。E2E（エンドツーエンド）のパイプラインを実行するために、`src/` ディレクトリ内のモジュールに依存しています。

* **`main.py`**: パイプラインを実行するためのCLIツール。
  * **引数:**
    * `--input`: 入力Excelへのパス (デフォルト: `docs/aitf様_企業名募集職種調査.xlsx`)
    * `--output`: 出力CSVへのパス (デフォルト: `output/results.csv`)
    * `--concurrency`: 並行処理するタスクの数 (デフォルト: 3)
    * `--headless`: ブラウザを非表示（ヘッドレスモード）で実行
    * `--dry-run`: ブラウザを起動せず、セットアップのみを検証
    * `--limit`: 最初のN社のみを処理（テスト用）
    * `--resume`: すでに処理された企業をスキップして再開
* **`src/pipeline.py`**: プロセス全体（入力の読み込み、並行処理の実行、出力の書き込み）をオーケストレーションします。
* **`src/agent.py`**: `browser_use` や `playwright` などのツールを使用して、AI/LLMとの対話とブラウザのナビゲーションロジックを処理します。
* **`src/models.py`**: AIの出力と内部データ状態を構造化するためのPydanticデータモデル。
* **`src/search_router.py`**: 特定の企業に対して最適な検索戦略（DuckDuckGo、特定ドメインなど）を決定します。
* **`src/data_loader.py`**: Excelファイルの安全な読み込みと、CSV/Excel形式への書き込みを処理します。
* **`src/prompts.py`**: AIモデルに送信されるシステムプロンプトと指示（インストラクション）が含まれています。

### 4. 補助スクリプト (`scripts/`)
プロジェクトのライフサイクルを通じて作成された多数のスクリプト群です。コンセプトごとに以下のように整理されています：

#### A. 検索と発見 (Search & Discovery: `scripts/search_discovery/`)
初期リードの発見、特定の企業の検索、または検索漏れの処理に特化したスクリプト。
* **該当ファイル:** `search_*.py` (`search_companies.py`, `search_81_111.py`など), `find_*.py` (`find_recruiters.py`など), `fast_search.py`, `run_missing.py`, `run_upgrade_*.py`, `final_search_*.py`.

#### B. データ処理 (Data Processing: `scripts/data_processing/`)
メインパイプラインの外部でリードデータをクリーニング、操作、結合、監査するためのスクリプト。
* **該当ファイル:** `clean_*.py` (`clean_leads.py`など), `merge_*.py` (`merge_leads.py`など), `consolidate_leads.py`, `recover_leads.py`, `audit_leads.py`, `create_slice.py`, `final_cleanup_placeholders.py`.

#### C. バッチ処理 (Batch Processing: `scripts/batch_processing/`)
特定のデータのかたまりを順次実行したり、大規模なメール/リード操作を処理するために作成されたスクリプト。
* **該当ファイル:** `process_batch_*.py` (`process_batch_2.py`など), `process_emails.py`, `process_leads.py`.

#### D. リードの最終化 (Lead Finalization: `scripts/lead_finalization/`)
入力ドキュメントの特定の行/インデックスについて、最終的な洗練されたリードをフォーマットして出力するために厳密に使用されるスクリプト。
* **該当ファイル:** `finalize_*.py` (`finalize_leads.py`, `finalize_leads_31_50.py`など), `finalize.py`.

#### E. 絞り込みと更新 (Refinement & Updates: `scripts/refinement_updates/`)
不正なデータの修正、過去の検索結果の絞り込み、または特定の企業のデータベース更新を行うために構築されたスクリプト。
* **該当ファイル:** `refine_search_*.py` (`refine_search_81_111.py`など), `update_*.py` (`update_exawizards.py`など), `fix_*.py` (`fix_leads_31_50.py`など), `restore_starley_tech.py`.

#### F. 検証と確認 (Verification & Validation: `scripts/verification_validation/`)
品質保証（QA）ツール。これらのスクリプトは、メールアドレスが有効であるか、身元情報がLinkedIn等のWebソースと一致するか、フォーマットが厳密であるかを確認します。
* **該当ファイル:** `verify_*.py` (`verify_people.py`など), `validate_*.py` (`validate_full_list.py`など), `strict_verify*.py`, `email_verify.py`, `check_labbase.py`, `final_check_*.py`.

#### G. テスト (Tests: `scripts/tests/`)
`src/` 内のアプリケーションが正しく動作することを確認するための統合テストおよび単体テストスクリプト。
* **該当ファイル:** `test_integration.py`.

### 5. データと出力 (Data & Outputs)
* **`data/html_dumps/`**: Webスクレイピングセッション（Bing, Google, DuckDuckGoの検索結果など）中にキャプチャされた生のHTMLスナップショット（`*.html`）が含まれています。
* **`docs/`**: ユーザーによって提供された入力用の `.xlsx` ファイルを保持します。
* **`output/`**: 生成された `results.csv` およびその他の最終エクスポート先です。
* **`logs/`**: パイプラインの実行によって自動生成された実行ログが保存されます。