import mysql.connector
import banco


def inserir_veiculo(modelo, placa):
    conn = banco.conectar_banco()
    if conn is None:
        return False
    try:
        cursor = conn.cursor()
        sql = "insert into tb_veiculos (modelo, placa) values (%s, %s)"
        cursor.execute(sql, (modelo, placa))
        conn.commit()
        cursor.close()
        return True
    except mysql.connector.Error as erro:
        print(erro)
        return False
    finally:
        conn.close()


def buscar_id_por_placa(placa):
    conn = banco.conectar_banco()
    if conn is None:
        return None
    try:
        cursor = conn.cursor()
        sql = "select id from tb_veiculos where placa = %s"
        cursor.execute(sql, (placa,))
        resultado = cursor.fetchone()
        cursor.close()
        if resultado is None:
            return None
        return resultado[0]
    except mysql.connector.Error as erro:
        print(erro)
        return None
    finally:
        conn.close()


def listar_veiculos():
    conn = banco.conectar_banco()
    if conn is None:
        return []
    try:
        cursor = conn.cursor()
        cursor.execute("select id, modelo, placa from tb_veiculos order by id")
        lista = cursor.fetchall()
        cursor.close()
        return lista
    except mysql.connector.Error as erro:
        print(erro)
        return []
    finally:
        conn.close()


def contar_veiculos():
    conn = banco.conectar_banco()
    if conn is None:
        return 0
    try:
        cursor = conn.cursor()
        cursor.execute("select count(*) from tb_veiculos")
        resultado = cursor.fetchone()
        cursor.close()
        return resultado[0]
    except mysql.connector.Error as erro:
        print(erro)
        return 0
    finally:
        conn.close()


def atualizar_veiculo(id_veiculo, modelo, placa):
    conn = banco.conectar_banco()
    if conn is None:
        return False
    try:
        cursor = conn.cursor()
        sql = "update tb_veiculos set modelo = %s, placa = %s where id = %s"
        cursor.execute(sql, (modelo, placa, id_veiculo))
        conn.commit()
        cursor.close()
        return True
    except mysql.connector.Error as erro:
        print(erro)
        return False
    finally:
        conn.close()


def deletar_veiculo(id_veiculo):
    conn = banco.conectar_banco()
    if conn is None:
        return False
    try:
        cursor = conn.cursor()
        sql = "delete from tb_veiculos where id = %s"
        cursor.execute(sql, (id_veiculo,))
        conn.commit()
        cursor.close()
        return True
    except mysql.connector.Error as erro:
        print(erro)
        return False
    finally:
        conn.close()


def salvar_movimentacao(tipo, horas, valor):
    conn = banco.conectar_banco()
    if conn is None:
        return False
    try:
        cursor = conn.cursor()
        sql = "insert into movimentacoes (tipo_movimento, horas, valor) values (%s, %s, %s)"
        cursor.execute(sql, (tipo, horas, valor))
        conn.commit()
        cursor.close()
        return True
    except mysql.connector.Error as erro:
        print(erro)
        return False
    finally:
        conn.close()