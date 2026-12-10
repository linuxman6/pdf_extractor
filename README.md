# pdf_extractor

複数のPDFファイルから埋め込み画像を**無加工（生バイナリ）のまま最速で一括抽出**するPythonツールです。  
Windows環境では、同梱のバッチファイルにPDFファイルをドラッグ＆ドロップするだけで簡単に実行できます。

## 主な特徴

* **画質劣化ゼロ（無加工出力）**: `PIL (Pillow)` 等によるデコード・再エンコードを行わず、PDF内部の元の画像バイナリ（JPEG, PNGなど）をそのまま書き出します。
* **マルチスレッドによる高速処理**: `ThreadPoolExecutor` を使用し、複数PDFの解析と画像ファイルの書き込みを並列化して高速に処理します。RAMディスク上での作業に最適化されています。
* **ドラッグ＆ドロップ対応**: `.bat` ファイルに複数のPDFをまとめてドロップするだけで、連番ファイルとして一括出力します。

## 必要環境

* Windows 10 / 11
* Python 3.x
* PyMuPDF (`fitz`)

## インストール

1. コマンドプロンプト（cmd）を開き、リポジトリをクローンします。

```cmd
git clone https://github.com/linuxman6/pdf_extractor.git
cd pdf_extractor
```

2. 必要なライブラリをインストールします。

```cmd
pip install pymupdf
```

## 使い方

### ドラッグ＆ドロップ（推奨）
1. `pdf_extractor.py` と実行用 `.bat` ファイルを同じフォルダに配置します。
2. 抽出したいPDFファイル（複数選択可）を `.bat` ファイルのアイコン上にドラッグ＆ドロップします。
3. 最初のPDFファイルと同じ階層に `extracted_all_images` フォルダが自動作成され、`img_0001.jpg` のような連番で画像が出力されます。

### コマンドプロンプト（CLI）
コマンドプロンプトから直接引数を渡して実行することも可能です。

```cmd
python pdf_extractor.py sample1.pdf sample2.pdf
```

## 注意事項

* 処理の最後に `os.system("pause")` を実行しているため、Windows以外のOS（macOS / Linux）で実行する場合は、末尾の `pause` 処理を削除してご使用ください。
* 同じPDF内に同一画像が複数回参照されている場合、参照回数分だけ抽出されます。

## License

This project is licensed under the MIT License - see the [LICENSE](LICENSE) file for details.


## ⚠️ 免責事項 (Disclaimer)
- 本ツールは、AI（Gemini）による開発・調整の支援を受けて作成されたものです。
- 動作の正確性には万全を期していますが、本ツールの使用によって生じたデータの破損、業務上の不利益、その他一切の損害について、開発者は責任を負いません。重要なデータの処理を行う前には、必ずバックアップをお取りいただき、ご利用は自己責任でお願いいたします。

## ✒️ 開発者情報 (Author)
- **開発者:** Linuxman（りなくす）
- **GitHub:** [linuxman6](https://github.com/linuxman6)
- **Blog:** [clear.orz blog](https://linuxman6.blogspot.com/)
- **X (旧Twitter):** [@clearorzhm](https://x.com/clearorzhm)
- **Email:** clearorzhm@gmail.com
