#!/bin/bash
set -e

psql -v ON_ERROR_STOP=1 --username "$POSTGRES_USER" --dbname "$POSTGRES_DB" <<-EOSQL
    -- Create extensions
    CREATE EXTENSION IF NOT EXISTS "uuid-ossp";
    
    -- Create indexes for better performance
    CREATE INDEX IF NOT EXISTS idx_data_records_category ON data_records(category);
    CREATE INDEX IF NOT EXISTS idx_data_records_created_at ON data_records(created_at);
    
    -- Grant permissions
    GRANT ALL PRIVILEGES ON DATABASE $POSTGRES_DB TO $POSTGRES_USER;
    
    -- Insert sample data
    INSERT INTO data_records (name, value, category, description) VALUES
        ('Sample Record 1', 100.50, 'vendas', 'Registro de exemplo 1'),
        ('Sample Record 2', 250.75, 'marketing', 'Registro de exemplo 2'),
        ('Sample Record 3', 180.25, 'operacoes', 'Registro de exemplo 3')
    ON CONFLICT DO NOTHING;
EOSQL

echo "Database initialization completed successfully!"
