from sqlalchemy import create_engine, text
import json

# 1. Engine de conexão
engine = create_engine("mysql+pymysql://admin:psw123@localhost:3306/challenge")

def get_product(id:int) -> dict | None:
    # O bloco 'with engine.connect()' abre e FECHA a conexão automaticamente
    with engine.connect() as conn:
        # 2. Consulta SQL normal com parâmetros (:id)
        sql = text("SELECT id, name, price FROM products WHERE id = :id_param")
        
        # Executa passando um dicionário para os parâmetros (Segurança!)
        result = conn.execute(sql, {"id_param": id})
        
        # Pega a primeira linha (ou None se não existir)
        res = result.fetchone()
        
        if res:
            return {
                "id": res.id,
                "name": res.name,
                "price": float(res.price)
            }
        
        return None

# --- TESTE DO SCRIPT ---
if __name__ == "__main__":
    print(json.dumps(get_product(1), indent=4, ensure_ascii=False))
    print('---')
    print(json.dumps(get_product(999), indent=4, ensure_ascii=False))
