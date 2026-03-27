#!/usr/bin/env python3
"""
Script test đơn giản - chỉ kiểm tra chunks thủ công
"""

import json
import os

def test_chunks():
    """Test các file chunks thủ công"""
    print("🔍 Test Chunks Thủ Công")
    print("=" * 40)
    
    chunk_dir = "data/chunks"
    
    # Kiểm tra thư mục
    if not os.path.exists(chunk_dir):
        print(f"❌ Thư mục {chunk_dir} không tồn tại")
        return
    
    # Lấy danh sách file
    chunk_files = [f for f in os.listdir(chunk_dir) if f.endswith('.json')]
    chunk_files.sort()
    
    print(f"📊 Tìm thấy {len(chunk_files)} file chunks:")
    
    # Kiểm tra từng file
    all_chunks = []
    for filename in chunk_files:
        filepath = os.path.join(chunk_dir, filename)
        try:
            with open(filepath, 'r', encoding='utf-8') as f:
                chunk = json.load(f)
                
            # Validate structure
            required_fields = ['chunk_id', 'text', 'source', 'section', 'order']
            missing_fields = [field for field in required_fields if field not in chunk]
            
            if missing_fields:
                print(f"  ❌ {filename}: Thiếu trường {missing_fields}")
            else:
                print(f"  ✅ {filename}:")
                print(f"     ID: {chunk['chunk_id']}")
                print(f"     Source: {chunk['source']}")
                print(f"     Section: {chunk['section']}")
                print(f"     Text: {chunk['text'][:50]}...")
                all_chunks.append(chunk)
                
        except Exception as e:
            print(f"  ❌ {filename}: Lỗi - {e}")
    
    print(f"\n📈 Tổng kết:")
    print(f"  - Tổng files: {len(chunk_files)}")
    print(f"  - Files hợp lệ: {len(all_chunks)}")
    print(f"  - Success rate: {len(all_chunks)/len(chunk_files)*100:.1f}%")
    
    # Test search đơn giản (text-based)
    if all_chunks:
        print(f"\n🔍 Test tìm kiếm đơn giản:")
        test_queries = [
            "Quyết định ban hành",
            "Luật giáo dục", 
            "Hội đồng trường"
        ]
        
        for query in test_queries:
            print(f"\n❓ Query: '{query}'")
            matches = []
            
            for chunk in all_chunks:
                if query.lower() in chunk['text'].lower():
                    matches.append(chunk)
            
            if matches:
                for match in matches:
                    print(f"  ✅ Found in Chunk {match['chunk_id']} ({match['source']})")
                    print(f"     {match['text'][:80]}...")
            else:
                print(f"  ❌ No matches found")

def test_api_structure():
    """Test cấu trúc API files"""
    print(f"\n🏗️ Test Cấu Trúc API")
    print("=" * 30)
    
    api_files = [
        'api_backend.py',
        'rag_core.py', 
        'guardrails.py',
        'evaluation.py',
        'frontend/index.html',
        'admin_portal.html'
    ]
    
    for file in api_files:
        if os.path.exists(file):
            print(f"  ✅ {file}")
        else:
            print(f"  ❌ {file} - NOT FOUND")

if __name__ == "__main__":
    print("🚀 Simple Test - Chatbot RAG System")
    print("=" * 50)
    
    # Test chunks
    test_chunks()
    
    # Test API structure
    test_api_structure()
    
    print(f"\n✅ Test hoàn thành!")
    print(f"\n📝 Next steps:")
    print(f"1. Fix sentence-transformers dependency")
    print(f"2. Chạy: python api_backend.py")
    print(f"3. Mở: frontend/index.html")
    print(f"4. Mở: admin_portal.html")
