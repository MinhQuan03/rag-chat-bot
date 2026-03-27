# Chatbot Học vụ/Hành chính - RAG System

Đồ án tốt nghiệp: Hệ thống chatbot học vụ/hành chính sử dụng công nghệ RAG (Retrieval-Augmented Generation)

## 🎯 Mục tiêu

Xây dựng chatbot thông minh hỗ trợ sinh viên và nhân viên trong các vấn đề học vụ và hành chính tại trường đại học, với khả năng:

- 🔍 Tìm kiếm thông tin chính xác từ tài liệu quy chế
- 🤖 Trả lời câu hỏi tự nhiên và phù hợp
- 📊 Logging và analytics hiệu suất
- 🛡️ Guardrails đảm bảo an toàn
- 📈 Framework đánh giá chất lượng
- 🛠️ Admin portal quản lý tri thức

## 🏗️ Kiến trúc hệ thống

```
┌─────────────────┐    ┌─────────────────┐    ┌─────────────────┐
│   Frontend      │    │   API Backend   │    │   RAG Core      │
│   (HTML/JS)     │◄──►│   (FastAPI)     │◄──►│   (Python)      │
└─────────────────┘    └─────────────────┘    └─────────────────┘
                                │                       │
                                ▼                       ▼
                       ┌─────────────────┐    ┌─────────────────┐
                       │  Guardrails     │    │  Vector Store   │
                       │  & Logging      │    │  (Embeddings)   │
                       └─────────────────┘    └─────────────────┘
```

## 📁 Cấu trúc thư mục

```
chatbot/
├── api_backend.py          # FastAPI server
├── rag_core.py            # RAG system core
├── guardrails.py          # Guardrails & logging
├── evaluation.py          # Evaluation framework
├── ingest.py              # PDF processing
├── build_vector_db.py     # Vector database creation
├── manual_chunker.py      # Manual chunking tool
├── extract_text.py        # Text extraction from PDF
├── requirements.txt       # Python dependencies
├── frontend/
│   └── index.html        # Chat interface
├── admin_portal.html      # Admin interface
├── data/
│   ├── chunks/           # JSON chunk files
│   ├── quy_che.pdf       # Source document
│   ├── embeddings.npy    # Vector embeddings
│   └── chatbot_logs.json # Interaction logs
└── README.md
```

## 🚀 Cài đặt và chạy

### 1. Cài đặt dependencies

```bash
# Tạo virtual environment (khuyến khích)
python -m venv venv
source venv/bin/activate  # Windows: venv\Scripts\activate

# Cài đặt packages
pip install -r requirements.txt
```

### 2. Chuẩn bị dữ liệu

```bash
# Trích xuất văn bản từ PDF
python extract_text.py

# Tạo chunks thủ công (nếu cần)
python manual_chunker.py

# Tạo vector database
python build_vector_db.py
```

### 3. Chạy hệ thống

```bash
# Chạy API backend
python api_backend.py

# Mở frontend: http://localhost:8000/docs (API docs)
# Mở chat interface: frontend/index.html
# Mở admin portal: admin_portal.html
```

## 📋 Các API endpoints

### Core Chatbot
- `POST /query` - Đặt câu hỏi cho chatbot
- `GET /health` - Kiểm tra trạng thái hệ thống

### Knowledge Management
- `GET /chunks` - Lấy danh sách chunks
- `POST /chunks` - Thêm chunk mới
- `GET /chunks/{id}` - Lấy chunk cụ thể
- `DELETE /chunks/{id}` - Xóa chunk
- `POST /reindex` - Tái tạo embeddings

### Analytics & Monitoring
- `GET /analytics` - Lấy analytics data
- `GET /logs` - Xem logs tương tác

## 🛡️ Guardrails System

Hệ thống guardrails đảm bảo:

- **Content Filtering**: Chặn câu hỏi không phù hợp (chính trị, tôn giáo, bạo lực)
- **Scope Control**: Giữ chatbot trong phạm vi học vụ/hành chính
- **Response Quality**: Lọc và kiểm tra chất lượng câu trả lời
- **Privacy Protection**: Ẩn thông tin cá nhân (SĐT, email)

## 📊 Evaluation Framework

Framework đánh giá bao gồm:

- **Retrieval Metrics**: Precision, Recall, F1-score
- **Response Quality**: Coherence, Completeness, Source Citation
- **Overall Scoring**: Grade A-F dựa trên performance tổng thể
- **Automated Testing**: Bộ test queries tự động

Chạy evaluation:
```bash
python evaluation.py
```

## 🔧 Admin Portal Features

Admin portal cung cấp:

- **Dashboard**: Thống kê hệ thống real-time
- **Chunk Management**: Thêm, sửa, xóa chunks
- **Analytics**: Xem top queries, user interactions
- **System Monitoring**: Health checks, performance metrics
- **Log Viewing**: Xem logs tương tác gần đây

## 📝 Logging & Analytics

Hệ thống logging ghi lại:

- User queries và responses
- Context chunks sử dụng
- Similarity scores
- Quality metrics
- Guardrails violations
- Session tracking

Analytics cung cấp:
- Total interactions
- Average quality scores
- Appropriate query rates
- Top queries
- Performance trends

## 🎨 Frontend Features

Chat interface với:
- Real-time messaging
- Context display với similarity scores
- Source citations
- Responsive design
- Vietnamese language support

## 🔧 Tùy chỉnh

### Thay đổi model embedding
```python
# Trong rag_core.py
rag = RAGSystem(model_name="all-MiniLM-L6-v2")  # hoặc model khác
```

### Cấu hình guardrails
```python
# Trong guardrails.py
self.forbidden_keywords = [...]  # Thêm từ khóa bị cấm
self.appropriate_topics = [...]  # Thêm chủ đề phù hợp
```

### Tùy chỉnh chunking
```python
# Trong manual_chunker.py
chunks = manual_chunk_text(text, chunk_size=1000, overlap=200)
```

## 🚀 Deployment

### Development
```bash
uvicorn api_backend:app --reload --host 0.0.0.0 --port 8000
```

### Production (sử dụng Docker)
```dockerfile
FROM python:3.9-slim
WORKDIR /app
COPY requirements.txt .
RUN pip install -r requirements.txt
COPY . .
EXPOSE 8000
CMD ["uvicorn", "api_backend:app", "--host", "0.0.0.0", "--port", "8000"]
```

## 📈 Performance Metrics

Target KPIs:
- **Response Time**: < 2 seconds
- **Accuracy**: > 85% relevant responses
- **User Satisfaction**: > 4.0/5.0
- **System Uptime**: > 99%

## 🤝 Đóng góp khoa học

1. **Evaluation Framework**: Phương pháp đánh giá RAG cho tiếng Việt
2. **Retrieval Optimization**: Cải thiện vector search cho văn bản pháp lý
3. **Hallucination Mitigation**: Giảm hallucination trong responses
4. **Policy Compliance**: Framework đảm bảo tuân thủ chính sách

## 📞 Hỗ trợ

- **Documentation**: Xem API docs tại `http://localhost:8000/docs`
- **Logs**: Check `data/chatbot_logs.json` cho detailed logs
- **Health Check**: `GET /health` endpoint

## 📄 License

Đồ án tốt nghiệp - Đại học Nguyễn Tất Thành

---

**Note**: Đây là hệ thống RAG hoàn chỉnh cho đồ án tốt nghiệp. Hệ thống đã được tích hợp đầy đủ các tính năng yêu cầu: RAG core, API backend, frontend, guardrails, logging, evaluation framework, và admin portal.
