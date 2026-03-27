import json
import os
from typing import List, Dict
import logging
from datetime import datetime
from gemini_llm import GeminiLLM

logger = logging.getLogger(__name__)

class SimpleRAGSystem:
    """
    RAG System đơn giản không cần sentence-transformers
    """
    
    def __init__(self, chunk_dir: str = "data/chunks", use_llm: bool = True):
        """Khởi tạo hệ thống RAG đơn giản"""
        self.chunk_dir = chunk_dir
        self.chunks = []
        self.use_llm = use_llm
        
        # Initialize LLM
        if use_llm:
            try:
                self.llm = GeminiLLM()
                logger.info("Gemini LLM initialized")
            except Exception as e:
                logger.warning(f"Failed to initialize LLM: {e}. Using simple responses.")
                self.use_llm = False
                self.llm = None
        else:
            self.llm = None
        
        self.load_chunks()
        
    def load_chunks(self):
        """Tải chunks thủ công"""
        if not os.path.exists(self.chunk_dir):
            logger.error(f"Thư mục {self.chunk_dir} không tồn tại")
            return
        
        chunk_files = [f for f in os.listdir(self.chunk_dir) if f.endswith('.json')]
        chunk_files.sort()
        
        self.chunks = []
        for filename in chunk_files:
            filepath = os.path.join(self.chunk_dir, filename)
            try:
                with open(filepath, 'r', encoding='utf-8') as f:
                    chunk = json.load(f)
                    if all(key in chunk for key in ['chunk_id', 'text', 'source', 'section', 'order']):
                        self.chunks.append(chunk)
            except Exception as e:
                logger.error(f"Lỗi khi đọc file {filename}: {e}")
                
        logger.info(f"Đã tải {len(self.chunks)} chunks")
        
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
                result['similarity_score'] = score / len(query_words) if query_words else 0
                results.append(result)
        
        # Sắp xếp theo score
        results.sort(key=lambda x: x['similarity_score'], reverse=True)
        
        return results[:top_k]
    
    def generate_response(self, query: str, top_k: int = 3) -> Dict:
        """Tạo response với Gemini LLM"""
        results = self.simple_search(query, top_k)
        
        if not results:
            response_text = "Xin lỗi, tôi không tìm thấy thông tin liên quan đến câu hỏi của bạn."
            if self.use_llm and self.llm:
                response_text = self.llm.generate_response(query, [])
        else:
            if self.use_llm and self.llm:
                # Use Gemini to generate response
                response_text = self.llm.generate_response(query, results)
            else:
                # Fallback to simple response
                context_text = "\n\n".join([f"📄 {r['source']}: {r['text']}" for r in results])
                response_text = f"Dựa trên thông tin tôi tìm thấy:\n\n{context_text}\n\n💡 Tôi đã tìm thấy {len(results)} kết quả liên quan đến câu hỏi của bạn."
        
        return {
            "query": query,
            "response": response_text,
            "context": results,
            "timestamp": datetime.now().isoformat()
        }
        
    def add_chunk(self, text: str, source: str = "Manual", section: str = "Custom"):
        """Thêm chunk mới"""
        chunk_id = len(self.chunks) + 1
        
        new_chunk = {
            "chunk_id": chunk_id,
            "text": text,
            "source": source,
            "section": section,
            "order": chunk_id
        }
        
        self.chunks.append(new_chunk)
        
        # Lưu chunk vào file
        filename = f"chunks-{chunk_id}.json"
        filepath = os.path.join(self.chunk_dir, filename)
        
        with open(filepath, 'w', encoding='utf-8') as f:
            json.dump(new_chunk, f, ensure_ascii=False, indent=4)
            
        logger.info(f"Đã thêm chunk {chunk_id}")
        
        return chunk_id
