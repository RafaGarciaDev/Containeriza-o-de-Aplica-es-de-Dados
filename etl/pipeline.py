import os
import time
import logging
import schedule
from datetime import datetime
from sqlalchemy import create_engine, Column, Integer, String, Float, DateTime, Text
from sqlalchemy.orm import sessionmaker, declarative_base
from sqlalchemy.sql import func
import pandas as pd
import numpy as np
import redis
from prometheus_client import Counter, Histogram, Gauge, start_http_server

# Configure logging
logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s - %(name)s - %(levelname)s - %(message)s'
)
logger = logging.getLogger(__name__)

# Prometheus metrics
ETL_RUNS = Counter('etl_pipeline_runs_total', 'Total ETL pipeline runs')
ETL_ERRORS = Counter('etl_pipeline_errors_total', 'Total ETL pipeline errors')
ETL_DURATION = Histogram('etl_pipeline_duration_seconds', 'ETL pipeline duration')
ETL_RECORDS_PROCESSED = Counter('etl_records_processed_total', 'Total records processed')
ETL_LAST_RUN = Gauge('etl_last_run_timestamp', 'Timestamp of last ETL run')

# Database connection
DATABASE_URL = os.getenv(
    "DATABASE_URL",
    "postgresql://datauser:datapass@postgres:5432/datadb"
)

REDIS_URL = os.getenv(
    "REDIS_URL",
    "redis://:redispass@redis:6379/0"
)

# SQLAlchemy setup
Base = declarative_base()

class DataRecord(Base):
    __tablename__ = "data_records"
    
    id = Column(Integer, primary_key=True, index=True)
    name = Column(String(255), nullable=False, index=True)
    value = Column(Float, nullable=False)
    category = Column(String(100), index=True)
    description = Column(Text)
    created_at = Column(DateTime(timezone=True), server_default=func.now())
    updated_at = Column(DateTime(timezone=True), onupdate=func.now())

engine = create_engine(DATABASE_URL, pool_pre_ping=True)
SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)

# Redis connection
redis_client = redis.from_url(REDIS_URL, decode_responses=True)

def extract_data():
    """
    Extract: Simula extração de dados de fontes externas
    Em produção, isso poderia vir de APIs, arquivos CSV, etc.
    """
    logger.info("Starting EXTRACT phase...")
    
    # Gerar dados sintéticos para demonstração
    categories = ['vendas', 'marketing', 'operacoes', 'financeiro', 'rh']
    
    data = {
        'name': [f'Item_{i}' for i in range(100)],
        'value': np.random.uniform(10, 1000, 100),
        'category': np.random.choice(categories, 100),
        'description': [f'Descrição do item {i}' for i in range(100)]
    }
    
    df = pd.DataFrame(data)
    logger.info(f"Extracted {len(df)} records")
    
    return df

def transform_data(df):
    """
    Transform: Limpa e transforma os dados
    """
    logger.info("Starting TRANSFORM phase...")
    
    # Remove duplicatas
    df = df.drop_duplicates(subset=['name'])
    
    # Normaliza valores
    df['value'] = df['value'].round(2)
    
    # Padroniza categorias
    df['category'] = df['category'].str.lower().str.strip()
    
    # Remove valores nulos
    df = df.dropna()
    
    # Adiciona timestamp
    df['processed_at'] = datetime.now()
    
    logger.info(f"Transformed {len(df)} records")
    
    return df

def load_data(df):
    """
    Load: Carrega dados no PostgreSQL
    """
    logger.info("Starting LOAD phase...")
    
    db = SessionLocal()
    records_loaded = 0
    
    try:
        for _, row in df.iterrows():
            # Verifica se já existe
            existing = db.query(DataRecord).filter(
                DataRecord.name == row['name']
            ).first()
            
            if existing:
                # Atualiza registro existente
                existing.value = row['value']
                existing.category = row['category']
                existing.description = row['description']
            else:
                # Cria novo registro
                record = DataRecord(
                    name=row['name'],
                    value=row['value'],
                    category=row['category'],
                    description=row['description']
                )
                db.add(record)
            
            records_loaded += 1
        
        db.commit()
        logger.info(f"Loaded {records_loaded} records to database")
        
        # Atualiza cache Redis
        redis_client.set('etl_last_run', datetime.now().isoformat())
        redis_client.set('etl_records_loaded', records_loaded)
        
    except Exception as e:
        db.rollback()
        logger.error(f"Error loading data: {e}")
        raise
    finally:
        db.close()
    
    return records_loaded

@ETL_DURATION.time()
def run_etl_pipeline():
    """
    Executa o pipeline ETL completo
    """
    logger.info("="*50)
    logger.info("Starting ETL Pipeline")
    logger.info("="*50)
    
    ETL_RUNS.inc()
    
    try:
        # Extract
        df = extract_data()
        
        # Transform
        df = transform_data(df)
        
        # Load
        records = load_data(df)
        
        # Update metrics
        ETL_RECORDS_PROCESSED.inc(records)
        ETL_LAST_RUN.set(time.time())
        
        logger.info("="*50)
        logger.info(f"ETL Pipeline completed successfully! Processed {records} records")
        logger.info("="*50)
        
    except Exception as e:
        ETL_ERRORS.inc()
        logger.error(f"ETL Pipeline failed: {e}", exc_info=True)
        raise

def main():
    """
    Main function - executa ETL em schedule
    """
    logger.info("ETL Service starting...")
    
    # Start Prometheus metrics server
    start_http_server(8001)
    logger.info("Prometheus metrics available on port 8001")
    
    # Aguarda os serviços ficarem prontos
    logger.info("Waiting for services to be ready...")
    time.sleep(10)
    
    # Executa uma vez no início
    logger.info("Running initial ETL pipeline...")
    try:
        run_etl_pipeline()
    except Exception as e:
        logger.error(f"Initial run failed: {e}")
    
    # Agenda execuções periódicas (a cada hora)
    schedule.every().hour.do(run_etl_pipeline)
    
    logger.info("ETL Service ready. Pipeline will run every hour.")
    
    # Loop principal
    while True:
        schedule.run_pending()
        time.sleep(60)

if __name__ == "__main__":
    main()
