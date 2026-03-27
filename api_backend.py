from fastapi import FastAPI, HTTPException, Depends
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel
from typing import List, Optional
import logging
from datetime import datetime
import json
import uuid
from simple_rag_core import SimpleRAGSystem

# Setup logging
logging.basicConfig(level=logging.INFO, format='%(asctime)s - %(levelname)s - %(message)s')
logger = logging.getLogger(__name__)

app = FastAPI(title="Chatbot Học vụ/Hành chính API", version="1.0.0")

# CORS middleware
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],  # Configure appropriately for production
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Pydantic models
class QueryRequest(BaseModel):
    query: str
    top_k: Optional[int] = 3
    user_id: Optional[str] = "anonymous"
    session_id: Optional[str] = None

class QueryResponse(BaseModel):
    query: str
    response: str
    context: List[dict]
    timestamp: str

class ChunkRequest(BaseModel):
    text: str
    source: Optional[str] = "Manual"
    section: Optional[str] = "Custom"

class ChunkResponse(BaseModel):
    chunk_id: int
    message: str

class HealthResponse(BaseModel):
    status: str
    timestamp: str
    total_chunks: int

# Global RAG system instance
rag_system = None

def get_rag_system():
    """Dependency to get RAG system instance"""
    global rag_system
    if rag_system is None:
        rag_system = SimpleRAGSystem()
    return rag_system

@app.get("/", response_model=dict)
async def root():
    """Root endpoint"""
    return {"message": "Chatbot Học vụ/Hành chính API", "version": "1.0.0"}

@app.get("/health", response_model=HealthResponse)
async def health_check(rag: SimpleRAGSystem = Depends(get_rag_system)):
    """Health check endpoint"""
    return HealthResponse(
        status="healthy",
        timestamp=datetime.now().isoformat(),
        total_chunks=len(rag.chunks)
    )

@app.post("/query", response_model=QueryResponse)
async def query_chatbot(
    request: QueryRequest, 
    rag: SimpleRAGSystem = Depends(get_rag_system)
):
    """
    Query the chatbot with a question
    """
    try:
        logger.info(f"Received query: {request.query}")
        
        # Generate response
        response = rag.generate_response(request.query, request.top_k)
        
        logger.info(f"Generated response with {len(response['context'])} context chunks")
        
        return QueryResponse(**response)
        
    except Exception as e:
        logger.error(f"Error processing query: {e}")
        raise HTTPException(status_code=500, detail=str(e))

@app.post("/chunks", response_model=ChunkResponse)
async def add_chunk(
    request: ChunkRequest, 
    rag: SimpleRAGSystem = Depends(get_rag_system)
):
    """
    Add a new chunk to the knowledge base
    
    Args:
        request: Chunk data with text, source, and section
        
    Returns:
        Chunk ID and success message
    """
    try:
        logger.info(f"Adding new chunk from source: {request.source}")
        
        # Add chunk
        rag.add_chunk(request.text, request.source, request.section)
        
        chunk_id = len(rag.chunks)
        
        return ChunkResponse(
            chunk_id=chunk_id,
            message=f"Successfully added chunk {chunk_id}"
        )
        
    except Exception as e:
        logger.error(f"Error adding chunk: {e}")
        raise HTTPException(status_code=500, detail=str(e))

@app.get("/chunks", response_model=List[dict])
async def list_chunks(rag: SimpleRAGSystem = Depends(get_rag_system)):
    """
    List all chunks in the knowledge base
    
    Returns:
        List of all chunks
    """
    try:
        return rag.chunks
        
    except Exception as e:
        logger.error(f"Error listing chunks: {e}")
        raise HTTPException(status_code=500, detail=str(e))

@app.get("/chunks/{chunk_id}", response_model=dict)
async def get_chunk(
    chunk_id: int, 
    rag: SimpleRAGSystem = Depends(get_rag_system)
):
    """
    Get a specific chunk by ID
    
    Args:
        chunk_id: ID of the chunk to retrieve
        
    Returns:
        Chunk data
    """
    try:
        for chunk in rag.chunks:
            if chunk['chunk_id'] == chunk_id:
                return chunk
                
        raise HTTPException(status_code=404, detail=f"Chunk {chunk_id} not found")
        
    except HTTPException:
        raise
    except Exception as e:
        logger.error(f"Error getting chunk {chunk_id}: {e}")
        raise HTTPException(status_code=500, detail=str(e))

@app.delete("/chunks/{chunk_id}", response_model=dict)
async def delete_chunk(
    chunk_id: int, 
    rag: SimpleRAGSystem = Depends(get_rag_system)
):
    """
    Delete a chunk by ID
    
    Args:
        chunk_id: ID of the chunk to delete
        
    Returns:
        Success message
    """
    try:
        # Find and remove chunk
        chunk_to_delete = None
        for i, chunk in enumerate(rag.chunks):
            if chunk['chunk_id'] == chunk_id:
                chunk_to_delete = rag.chunks.pop(i)
                break
                
        if not chunk_to_delete:
            raise HTTPException(status_code=404, detail=f"Chunk {chunk_id} not found")
        
        # Delete file
        import os
        chunk_file = f"data/chunks/chunks-{chunk_id}.json"
        if os.path.exists(chunk_file):
            os.remove(chunk_file)
        
        # Recreate embeddings
        rag.create_embeddings()
        rag.save_embeddings()
        
        logger.info(f"Deleted chunk {chunk_id}")
        
        return {"message": f"Successfully deleted chunk {chunk_id}"}
        
    except HTTPException:
        raise
    except Exception as e:
        logger.error(f"Error deleting chunk {chunk_id}: {e}")
        raise HTTPException(status_code=500, detail=str(e))

@app.post("/reindex", response_model=dict)
async def reindex_embeddings(rag: SimpleRAGSystem = Depends(get_rag_system)):
    """
    Rebuild chunks (simple version - no embeddings)
    """
    try:
        logger.info("Rebuilding chunks...")
        
        # Simple reload chunks
        rag.load_chunks()
        
        return {
            "message": "Successfully reloaded chunks",
            "total_chunks": len(rag.chunks)
        }
        
    except Exception as e:
        logger.error(f"Error rebuilding chunks: {e}")
        raise HTTPException(status_code=500, detail=str(e))

if __name__ == "__main__":
    import uvicorn
    
    print("Starting Chatbot API Server...")
    print("API Documentation: http://localhost:8000/docs")
    
    uvicorn.run("api_backend:app", host="0.0.0.0", port=8000, reload=True)
