# PDF Table Extractor (minimal)

このプロジェクトは、1ページ目の罫線ありテーブルを抽出して、必要な列だけを `output.csv` として保存する最小構成のサンプルです。

前提
- Python 3.13
- Windows 環境では `camelot-py` が依存する `ghostscript` と `opencv` の追加インストールが必要な場合があります。

使い方

1. 仮想環境作成（推奨）

   python -m venv .venv
   .\.venv\Scripts\Activate.ps1

2. 依存関係インストール

   pip install -r requirements.txt

3. 実行

   python extract_table.py path\to\input.pdf

出力
- カレントディレクトリに `output.csv` が作成されます（最初のテーブルの先頭3列を保存するサンプル）。

拡張ポイント
- `extract_first_page_tables` で `pages` 引数を変更すれば複数ページに対応できます。
- `selected_df = df.iloc[:, :3]` の部分をカラム名指定に変更すれば必要列だけを抽出できます。
