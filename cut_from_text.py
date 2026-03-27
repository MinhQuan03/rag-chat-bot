#!/usr/bin/env python3
"""
Cắt chunk từ text input trực tiếp
"""

import json
import os
from manual_chunker import manual_chunk_text, save_chunks_to_files

def cut_from_input_text():
    """Cắt chunk từ text input"""
    print("✂️ Cắt Chunk Từ Text Input")
    print("=" * 40)
    
    # Text mẫu - bạn có thể thay đổi
    sample_text = """
    QUYẾT ĐỊNH BAN HÀNH QUY CHẾ TỔ CHỨC VÀ HOẠT ĐỘNG
    CỦA TRƯỜNG ĐẠI HỌC NGUYỄN TẤT THÀNH
    
    Hội đồng trường đại học Nguyễn Tất Thành,
    Căn cứ Luật giáo dục ngày 18 tháng 6 năm 2012;
    Căn cứ Nghị định số 73/2015/NĐ-CP ngày 08/6/2015 của Chính phủ;
    Xét đề nghị của Hiệu trưởng trường Đại học Nguyễn Tất Thành,
    
    QUYẾT ĐỊNH:
    
    Điều 1. Ban hành kèm theo Quy chế tổ chức và hoạt động của trường Đại học Nguyễn Tất Thành.
    
    Điều 2. Quy chế này có hiệu lực kể từ ngày ký quyết định.
    
    Điều 3. Hiệu trưởng, các đơn vị liên quan chịu trách nhiệm thi hành Quyết định này.
    """
    
    # Tùy chỉnh chunking
    chunk_size = 200  # Kích thước mỗi chunk
    overlap = 50      # Độ chồng lấn
    
    print(f"📏 Cấu hình:")
    print(f"   - Chunk size: {chunk_size} chars")
    print(f"   - Overlap: {overlap} chars")
    print(f"   - Text length: {len(sample_text)} chars")
    
    # Cắt text
    print(f"\n✂️ Đang cắt text...")
    chunks = manual_chunk_text(sample_text, chunk_size, overlap)
    
    print(f"✅ Đã tạo {len(chunks)} chunks:")
    
    # Hiển thị kết quả
    for i, chunk in enumerate(chunks, 1):
        print(f"\n📄 Chunk {i}:")
        print(f"   ID: {chunk['chunk_id']}")
        print(f"   Source: {chunk['source']}")
        print(f"   Section: {chunk['section']}")
        print(f"   Text: {chunk['text']}")
        print(f"   Length: {len(chunk['text'])} chars")
    
    # Lưu chunks
    print(f"\n💾 Lưu chunks...")
    save_chunks_to_files(chunks)
    
    print(f"✅ Hoàn thành! Check data/chunks/")

def cut_from_custom_text():
    """Cắt chunk từ custom text"""
    print("📝 Nhập text của bạn (nhập 'DONE' để kết thúc):")
    
    lines = []
    while True:
        line = input("> ")
        if line.strip() == "DONE":
            break
        lines.append(line)
    
    text = "\n".join(lines)
    
    if not text.strip():
        print("❌ Không có text để cắt!")
        return
    
    # Tùy chỉnh
    chunk_size = int(input("Chunk size (mặc định 200): ") or "200")
    overlap = int(input("Overlap (mặc định 50): ") or "50")
    
    # Cắt
    chunks = manual_chunk_text(text, chunk_size, overlap)
    
    print(f"\n✅ Đã tạo {len(chunks)} chunks:")
    for chunk in chunks:
        print(f"   - Chunk {chunk['chunk_id']}: {len(chunk['text'])} chars")
    
    # Lưu
    save_chunks_to_files(chunks)

if __name__ == "__main__":
    print("🚀 Tool Cắt Chunk Từ Text")
    print("=" * 30)
    
    choice = input("Chọn:\n1. Dùng text mẫu\n2. Nhập text custom\nChoice (1/2): ")
    
    if choice == "1":
        cut_from_input_text()
    elif choice == "2":
        cut_from_custom_text()
    else:
        print("❌ Lựa chọn không hợp lệ!")
