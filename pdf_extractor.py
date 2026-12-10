import os
import sys
import fitz  # PyMuPDF
from concurrent.futures import ThreadPoolExecutor

def process_single_pdf(args):
    """PDFを解析し、内部の生バイナリ（無加工データ）のままリスト化して返す"""
    pdf_path, pdf_index, total_pdfs = args
    if not pdf_path.lower().endswith('.pdf'):
        return []

    print(f"解析中 ({pdf_index}/{total_pdfs}): {os.path.basename(pdf_path)}")
    extracted_images = []
    
    try:
        doc = fitz.open(pdf_path)
        for page_num in range(len(doc)):
            page = doc.load_page(page_num)
            image_list = page.get_images(full=True)
            
            for img in image_list:
                xref = img[0]
                # extract_image で取得できる生のバイナリデータをそのまま回収（PILによる再保存はしない）
                base_image = doc.extract_image(xref)
                extracted_images.append((base_image["image"], base_image["ext"]))
                
    except Exception as e:
        print(f"エラー: {os.path.basename(pdf_path)} の解析失敗。\n{str(e)}")
        
    return extracted_images

def save_raw_image_worker(args):
    """RAMディスクへ生バイナリデータをダイレクトに高速書き込み"""
    image_bytes, image_ext, global_idx, output_dir = args
    try:
        image_name = f"img_{global_idx:04d}.{image_ext}"
        image_path = os.path.join(output_dir, image_name)
        
        # PIL(Image)を介さず、Python標準のファイルオープンでバイナリを直接叩き込む
        with open(image_path, "wb") as f:
            f.write(image_bytes)
    except Exception:
        pass

def extract_all_images_raw_ramdisk(pdf_paths):
    first_pdf_path = pdf_paths[0]
    base_dir = os.path.dirname(first_pdf_path)
    output_dir = os.path.join(base_dir, "extracted_all_images")
    
    if not os.path.exists(output_dir):
        os.makedirs(output_dir)
        
    print(f"共通保存先 (RAMディスク・無加工出力): {output_dir}\n")

    # --- 1. PDFの生データ並列回収 ---
    analysis_tasks = [(path, idx + 1, len(pdf_paths)) for idx, path in enumerate(pdf_paths)]
    all_image_data = []
    
    cpu_cores = os.cpu_count() or 1
    max_workers = cpu_cores * 2
    
    print("--- 1. 生バイナリデータ回収開始 ---")
    with ThreadPoolExecutor(max_workers=max_workers) as executor:
        results = executor.map(process_single_pdf, analysis_tasks)
        for res in results:
            all_image_data.extend(res)

    if not all_image_data:
        print("抽出可能な画像が見つかりませんでした。")
        return

    # --- 2. RAMディスクへの生バイナリ直接ダンプ ---
    print(f"\n--- 2. RAMディスクへのダイレクト書き込み開始 ({len(all_image_data)} 枚) ---")
    
    save_tasks = []
    for idx, (img_bytes, img_ext) in enumerate(all_image_data):
        global_idx = idx + 1
        save_tasks.append((img_bytes, img_ext, global_idx, output_dir))
        
    # 計算負荷が皆無で完全にI/O（RAMディスクの速度）に依存するため、多めのスレッドで一気に並列処理
    write_workers = min(64, max_workers * 2)
    with ThreadPoolExecutor(max_workers=write_workers) as executor:
        executor.map(save_raw_image_worker, save_tasks)

    print(f"----------------------------------------")
    print(f"無加工・最速ダンプが完了しました！")
    print(f"合計 {len(pdf_paths)} 個のPDF -> 計 {len(all_image_data)} 枚の画像")

if __name__ == "__main__":
    if len(sys.argv) > 1:
        extract_all_images_raw_ramdisk(sys.argv[1:])
        os.system("pause")
    else:
        print("PDFファイルをこのアイコンにドラッグ＆ドロップしてください。")
        os.system("pause")
