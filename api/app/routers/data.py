from fastapi import APIRouter, Depends, HTTPException, Query
from sqlalchemy.orm import Session
from typing import List, Optional
import json
import logging

from app.database import get_db, get_redis
from app.models import (
    DataRecord, DataRecordCreate, DataRecordUpdate, 
    DataRecordResponse, DataRecordList
)

router = APIRouter()
logger = logging.getLogger(__name__)

CACHE_TTL = 300  # 5 minutes

@router.post("/data", response_model=DataRecordResponse, status_code=201)
async def create_data(
    data: DataRecordCreate,
    db: Session = Depends(get_db),
    redis_client = Depends(get_redis)
):
    """
    Criar um novo registro de dados
    """
    try:
        db_record = DataRecord(**data.model_dump())
        db.add(db_record)
        db.commit()
        db.refresh(db_record)
        
        # Invalidate cache
        redis_client.delete("data_list")
        
        logger.info(f"Created record with ID: {db_record.id}")
        return db_record
    
    except Exception as e:
        db.rollback()
        logger.error(f"Error creating record: {e}")
        raise HTTPException(status_code=500, detail="Error creating record")

@router.get("/data", response_model=DataRecordList)
async def list_data(
    page: int = Query(1, ge=1),
    page_size: int = Query(10, ge=1, le=100),
    category: Optional[str] = None,
    db: Session = Depends(get_db),
    redis_client = Depends(get_redis)
):
    """
    Listar registros com paginação e filtros opcionais
    """
    cache_key = f"data_list:{page}:{page_size}:{category}"
    
    # Try cache first
    cached = redis_client.get(cache_key)
    if cached:
        logger.info(f"Cache hit for key: {cache_key}")
        return json.loads(cached)
    
    # Query database
    query = db.query(DataRecord)
    
    if category:
        query = query.filter(DataRecord.category == category)
    
    total = query.count()
    
    items = query.offset((page - 1) * page_size).limit(page_size).all()
    
    result = DataRecordList(
        total=total,
        items=items,
        page=page,
        page_size=page_size
    )
    
    # Cache result
    redis_client.setex(
        cache_key,
        CACHE_TTL,
        result.model_dump_json()
    )
    
    return result

@router.get("/data/{record_id}", response_model=DataRecordResponse)
async def get_data(
    record_id: int,
    db: Session = Depends(get_db),
    redis_client = Depends(get_redis)
):
    """
    Buscar registro por ID
    """
    cache_key = f"data:{record_id}"
    
    # Try cache
    cached = redis_client.get(cache_key)
    if cached:
        return json.loads(cached)
    
    record = db.query(DataRecord).filter(DataRecord.id == record_id).first()
    
    if not record:
        raise HTTPException(status_code=404, detail="Record not found")
    
    # Cache result
    redis_client.setex(
        cache_key,
        CACHE_TTL,
        DataRecordResponse.model_validate(record).model_dump_json()
    )
    
    return record

@router.put("/data/{record_id}", response_model=DataRecordResponse)
async def update_data(
    record_id: int,
    data: DataRecordUpdate,
    db: Session = Depends(get_db),
    redis_client = Depends(get_redis)
):
    """
    Atualizar registro existente
    """
    record = db.query(DataRecord).filter(DataRecord.id == record_id).first()
    
    if not record:
        raise HTTPException(status_code=404, detail="Record not found")
    
    # Update fields
    update_data = data.model_dump(exclude_unset=True)
    for field, value in update_data.items():
        setattr(record, field, value)
    
    try:
        db.commit()
        db.refresh(record)
        
        # Invalidate cache
        redis_client.delete(f"data:{record_id}")
        redis_client.delete("data_list")
        
        logger.info(f"Updated record ID: {record_id}")
        return record
    
    except Exception as e:
        db.rollback()
        logger.error(f"Error updating record: {e}")
        raise HTTPException(status_code=500, detail="Error updating record")

@router.delete("/data/{record_id}", status_code=204)
async def delete_data(
    record_id: int,
    db: Session = Depends(get_db),
    redis_client = Depends(get_redis)
):
    """
    Deletar registro
    """
    record = db.query(DataRecord).filter(DataRecord.id == record_id).first()
    
    if not record:
        raise HTTPException(status_code=404, detail="Record not found")
    
    try:
        db.delete(record)
        db.commit()
        
        # Invalidate cache
        redis_client.delete(f"data:{record_id}")
        redis_client.delete("data_list")
        
        logger.info(f"Deleted record ID: {record_id}")
        return None
    
    except Exception as e:
        db.rollback()
        logger.error(f"Error deleting record: {e}")
        raise HTTPException(status_code=500, detail="Error deleting record")

@router.get("/data/stats/summary")
async def get_stats(
    db: Session = Depends(get_db),
    redis_client = Depends(get_redis)
):
    """
    Obter estatísticas dos dados
    """
    cache_key = "data_stats"
    
    # Try cache
    cached = redis_client.get(cache_key)
    if cached:
        return json.loads(cached)
    
    from sqlalchemy import func
    
    stats = db.query(
        func.count(DataRecord.id).label('total_records'),
        func.avg(DataRecord.value).label('average_value'),
        func.max(DataRecord.value).label('max_value'),
        func.min(DataRecord.value).label('min_value'),
        func.count(func.distinct(DataRecord.category)).label('unique_categories')
    ).first()
    
    result = {
        "total_records": stats.total_records or 0,
        "average_value": float(stats.average_value) if stats.average_value else 0,
        "max_value": float(stats.max_value) if stats.max_value else 0,
        "min_value": float(stats.min_value) if stats.min_value else 0,
        "unique_categories": stats.unique_categories or 0
    }
    
    # Cache for 1 minute
    redis_client.setex(cache_key, 60, json.dumps(result))
    
    return result
