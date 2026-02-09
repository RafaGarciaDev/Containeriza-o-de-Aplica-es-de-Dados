from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from sqlalchemy import text
import redis

from app.database import get_db, get_redis

router = APIRouter()

@router.get("/health")
async def health_check(
    db: Session = Depends(get_db),
    redis_client: redis.Redis = Depends(get_redis)
):
    """
    Health check endpoint para verificar status de todos os serviços
    """
    health_status = {
        "status": "healthy",
        "services": {}
    }
    
    # Check database
    try:
        db.execute(text("SELECT 1"))
        health_status["services"]["database"] = "healthy"
    except Exception as e:
        health_status["status"] = "unhealthy"
        health_status["services"]["database"] = f"unhealthy: {str(e)}"
    
    # Check Redis
    try:
        redis_client.ping()
        health_status["services"]["redis"] = "healthy"
    except Exception as e:
        health_status["status"] = "unhealthy"
        health_status["services"]["redis"] = f"unhealthy: {str(e)}"
    
    return health_status

@router.get("/ready")
async def readiness_check():
    """
    Readiness check para Kubernetes
    """
    return {"ready": True}

@router.get("/live")
async def liveness_check():
    """
    Liveness check para Kubernetes
    """
    return {"alive": True}
