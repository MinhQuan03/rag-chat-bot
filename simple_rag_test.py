#!/usr/bin/env python3
"""
Simple RAG Test - không cần sentence-transformers
"""

import json
import os
from typing import List, Dict
import numpy as np

class SimpleRAG:
    """RAG system đơn giản dùng text search"""
    
    def __init__(self, chunk_dir: str = "data/chunks"):
        self.chunk_dir = chunk_dir
        self.chunks = []
        self.load_chunks()
    
    def load_chunks(self):
        """Tải chunks thủ công"""
        if not os.path.exists(self.chunk_dir):
            print(f"❌ Thư mục {self.chunk_dir} không tồn tại")
            return
        
        chunk_files = [f for f in os.listdir(self.chunk_dir) if f.endswith('.json')]
        chunk_files.sort()
        
        for filename in chunk_files:
            filepath = os.path.join(self.chunk_dir, filename)
            try:
                with open(filepath, 'r', encoding='utf-8') as f:
                    chunk = json.load(f)
                    if all(key in chunk for key in ['chunk_id', 'text', 'source', 'section', 'order']):
                        self.chunks.append(chunk)
            except Exception as e:
                print(f"❌ Lỗi đọc {filename}: {e}")
        
        print(f"✅ Đã tải {len(self.chunks)} chunks")
    
    def simple_search(self, query: str, top_k: int = 3) -> List[Dict]:
        """Tìm kiếm đơn giản dựa trên keyword matching"""
        query_lower = query.lower()
        results = []
        
        for chunk in self.chunks:
            text_lower = chunk['text'].lower()
            
            # Tính điểm tương đồng đơn giản
            score = 0
            
            # Keyword matching
            query_words = query_lower.split()
            for word in query_words:
                if word in text_lower:
                    score += 1
            
            # Exact phrase bonus
            if query_lower in text_lower:
                score += 5
            
            if score > 0:
                result = chunk.copy()
                result['similarity_score'] = score / len(query_words)  # Normalize
                results.append(result)
        
        # Sắp xếp theo score
        results.sort(key=lambda x: x['similarity_score'], reverse=True)
        
        return results[:top_k]
    
    def generate_response(self, query: str, top_k: int = 3) -> Dict:
        """Tạo response đơn giản"""
        results = self.simple_search(query, top_k)
        
        if not results:
            return {
                "query": query,
                "response": "Xin lỗi, tôi không tìm thấy thông tin liên quan đến câu hỏi của bạn.",
                "context": [],
                "found": False
            }
        
        # Tạo response từ context
        context_text = "\n\n".join([f"📄 {r['source']}: {r['text']}" for r in results])
        
        response = f"Dựa trên thông tin tôi tìm thấy:\n\n{context_text}\n\n💡 Tôi đã tìm thấy {len(results)} kết quả liên quan đến câu hỏi của bạn."
        
        return {
            "query": query,
            "response": response,
            "context": results,
            "found": True
        }

def test_simple_rag():
    """Test simple RAG system"""
    print("🤖 Simple RAG Test")
    print("=" * 40)
    
    # Khởi tạo RAG
    rag = SimpleRAG()
    
    if not rag.chunks:
        print("❌ Không có chunks để test")
        return
    
    # Test queries
    test_queries = [
        "Quyết định ban hành quy chế",
        "Căn cứ luật giáo dục",
        "Hội đồng trường",
        "Quy chế tổ chức hoạt động",
        "Đại học Nguyễn Tất Thành"
    ]
    
    print(f"\n🔍 Testing với {len(test_queries)} queries:")
    print("-" * 50)
    
    for i, query in enumerate(test_queries, 1):
        print(f"\n{i}. ❓ Query: '{query}'")
        
        # Search
        results = rag.simple_search(query, top_k=2)
        
        if results:
            print(f"   ✅ Found {len(results)} results:")
            for j, result in enumerate(results, 1):
                print(f"      {j}. Chunk {result['chunk_id']} (Score: {result['similarity_score']:.3f})")
                print(f"         Source: {result['source']}")
                print(f"         Text: {result['text'][:60]}...")
        else:
            print("   ❌ No results found")
        
        # Generate response
        response_data = rag.generate_response(query)
        print(f"\n   💬 Response Preview:")
        print(f"      {response_data['response'][:150]}...")
        print(f"      Found: {response_data['found']}")
    
    print(f"\n✅ Test hoàn thành!")

def show_chunks_info():
    """Hiển thị thông tin chi tiết chunks"""
    print("📋 Chunks Information")
    print("=" * 30)
    
    rag = SimpleRAG()
    
    for chunk in rag.chunks:
        print(f"\n📄 Chunk {chunk['chunk_id']}:")
        print(f"   Source: {chunk['source']}")
        print(f"   Section: {chunk['section']}")
        print(f"   Order: {chunk['order']}")
        print(f"   Text: {chunk['text']}")
        print(f"   Length: {len(chunk['text'])} chars")

if __name__ == "__main__":
    print("🚀 Simple RAG Test - No Dependencies Required")
    print("=" * 60)
    
    # Show chunks info
    show_chunks_info()
    
    # Test RAG
    test_simple_rag()
    
    print(f"\n📝 Next Steps:")
    print(f"1. Mở frontend/index.html trong browser")
    print(f"2. Chạy API: python api_backend.py (sau khi fix dependencies)")
    print(f"3. Test với real queries")
