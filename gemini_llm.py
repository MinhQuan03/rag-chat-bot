import google.generativeai as genai
import os
from typing import Dict, List
import logging

logger = logging.getLogger(__name__)

class GeminiLLM:
    """
    Gemini LLM Integration
    """
    
    def __init__(self, api_key: str = None):
        """
        Khởi tạo Gemini LLM
        
        Args:
            api_key: Gemini API key
        """
        self.api_key = api_key or os.getenv('GEMINI_API_KEY') or "AIzaSyAUjQm1p9J6HxmsIWcb3d39wc7RNoWsu40"
        if not self.api_key:
            raise ValueError("Gemini API key is required. Set GEMINI_API_KEY environment variable or pass api_key parameter.")
        
        # Configure API
        genai.configure(api_key=self.api_key)
        
        # Initialize model
        self.model = genai.GenerativeModel('gemini-2.5-flash')
        logger.info("Gemini LLM initialized successfully")
    
    def generate_response(self, query: str, context: List[Dict] = None) -> str:
        """
        Generate response using Gemini
        
        Args:
            query: User query
            context: Retrieved context from RAG
            
        Returns:
            Generated response
        """
        try:
            # Build prompt with context
            prompt = self._build_prompt(query, context)
            
            # Generate response
            response = self.model.generate_content(prompt)
            
            logger.info(f"Generated response for query: {query[:50]}...")
            return response.text
            
        except Exception as e:
            logger.error(f"Error generating response: {e}")
            return f"Xin lỗi, có lỗi xảy ra khi tạo phản hồi: {str(e)}"
    
    def _build_prompt(self, query: str, context: List[Dict] = None) -> str:
        """
        Build prompt with context for Gemini
        
        Args:
            query: User query
            context: Retrieved context
            
        Returns:
            Formatted prompt
        """
        prompt = f"""Bạn là một trợ lý học vụ/hành chính của trường Đại học Nguyễn Tất Thành. Hãy trả lời câu hỏi của sinh viên dựa trên thông tin được cung cấp.

Câu hỏi: {query}
"""
        
        if context and len(context) > 0:
            prompt += "\nThông tin tham khảo:\n"
            for i, ctx in enumerate(context, 1):
                prompt += f"\n{i}. Nguồn: {ctx.get('source', 'Unknown')}\n"
                prompt += f"   Nội dung: {ctx.get('text', '')}\n"
        
        prompt += f"""
Hãy trả lời câu hỏi trên một cách:
- Chính xác dựa trên thông tin cung cấp
- Thân thiện và chuyên nghiệp
- Ngắn gọn nhưng đầy đủ thông tin
- Nếu không tìm thấy thông tin, hãy nói rõ

Trả lời bằng tiếng Việt:"""
        
        return prompt
    
    def chat_with_context(self, query: str, context: List[Dict] = None, chat_history: List[Dict] = None) -> str:
        """
        Chat with context and history
        
        Args:
            query: User query
            context: Retrieved context
            chat_history: Previous conversation
            
        Returns:
            Generated response
        """
        try:
            # Build chat prompt
            prompt = self._build_chat_prompt(query, context, chat_history)
            
            # Generate response
            response = self.model.generate_content(prompt)
            
            return response.text
            
        except Exception as e:
            logger.error(f"Error in chat with context: {e}")
            return f"Xin lỗi, có lỗi xảy ra: {str(e)}"
    
    def _build_chat_prompt(self, query: str, context: List[Dict] = None, chat_history: List[Dict] = None) -> str:
        """
        Build prompt for chat with history
        """
        prompt = """Bạn là một trợ lý học vụ/hành chính của trường Đại học Nguyễn Tất Thành. Hãy trò chuyện và trả lời câu hỏi của sinh viên.
"""
        
        # Add context if available
        if context and len(context) > 0:
            prompt += "\nThông tin tham khảo:\n"
            for i, ctx in enumerate(context, 1):
                prompt += f"\n{i}. {ctx.get('source', 'Unknown')}: {ctx.get('text', '')}\n"
        
        # Add chat history
        if chat_history:
            prompt += "\nLịch sử trò chuyện:\n"
            for msg in chat_history[-5:]:  # Last 5 messages
                role = "Người dùng" if msg.get('role') == 'user' else "Trợ lý"
                prompt += f"{role}: {msg.get('content', '')}\n"
        
        prompt += f"\nNgười dùng: {query}\n"
        prompt += "Trợ lý (trả lời bằng tiếng Việt):"
        
        return prompt

# Test function
def test_gemini():
    """Test Gemini LLM"""
    try:
        llm = GeminiLLM()
        
        # Test simple query
        response = llm.generate_response("Xin chào")
        print(f"Gemini response: {response}")
        
        # Test with context
        context = [{
            'source': 'Test',
            'text': 'Đây là thông tin test về quy chế trường Đại học Nguyễn Tất Thành'
        }]
        
        response = llm.generate_response("Quy chế trường là gì?", context)
        print(f"Response with context: {response}")
        
    except Exception as e:
        print(f"Error testing Gemini: {e}")

if __name__ == "__main__":
    test_gemini()
