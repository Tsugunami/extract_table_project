"""
シンプルな PDF 表抽出スクリプト（1ページ目のみ）
要件:
 - camelot-py と pandas を利用
 - 罫線ありの表を想定
 - 1ページ目のみ処理
 - 出力は output.csv
 - 列選択や複数ページ対応に拡張しやすい構成

使い方:
  python extract_table.py input.pdf

"""
import sys
from pathlib import Path

import pandas as pd

# camelot は PDF からテーブルを抽出するライブラリ
# 注意: camelot は内部で ghostscript と opencv を利用することがあるため
# 環境依存の準備が必要な場合があります（README に記載）
import camelot


def extract_first_page_tables(pdf_path: Path):
    """PDF の 1 ページ目からテーブルを抽出して DataFrame のリストを返す"""
    # flavor='lattice' は罫線（線あり）テーブル向け。stream は線なし向け
    tables = camelot.read_pdf(str(pdf_path), pages='1', flavor='lattice')
    dfs = [t.df for t in tables]
    return dfs


def main():
    if len(sys.argv) < 2:
        print("Usage: python extract_table.py input.pdf")
        sys.exit(1)

    pdf_file = Path(sys.argv[1])
    if not pdf_file.exists():
        print(f"File not found: {pdf_file}")
        sys.exit(1)

    dfs = extract_first_page_tables(pdf_file)

    if not dfs:
        print("No tables found on page 1")
        sys.exit(0)

    # 今回は最初のテーブルだけを使う（拡張しやすいようにここを書き換えられる）
    df = dfs[0]

    # 必要な列だけを選ぶ処理（例: カラム名で指定）。
    # 今は最初の3列だけを保存するサンプル。必要に応じて変更してください。
    # df.columns は文字列 index になる場合があるので注意。
    selected_df = df.iloc[:, :3]

    output_path = Path('output.csv')
    selected_df.to_csv(output_path, index=False, header=True)

    print(f"Saved selected columns to {output_path}")


if __name__ == '__main__':
    main()
