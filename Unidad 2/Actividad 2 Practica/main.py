from Scanner import Scanner
from Token import Token
from TokenTypes import TokenType


def clasificar_token(token: Token) -> list[str]:
    """Devuelve las categorías léxicas aplicables usando los métodos auxiliares de Token."""
    categorias = []

    if token.is_sentence():
        categorias.append("SENTENCIA")
    if token.is_numeric():
        categorias.append("NUMERO")
    if token.is_string():
        categorias.append("CADENA")
    if token.is_boolean():
        categorias.append("BOOLEANO")
    if token.is_identifier():
        categorias.append("IDENTIFICADOR")
    if token.is_color():
        categorias.append("COLOR")
    if token.is_direction():
        categorias.append("DIRECCION")
    if token.is_comment():
        categorias.append("COMENTARIO")
    if token.is_eof():
        categorias.append("EOF")

    if token.is_keyword():
        categorias.append("PALABRA_CLAVE")
    if token.is_if():
        categorias.append("SI")
    if token.is_then():
        categorias.append("ENTONCES")
    if token.is_else():
        categorias.append("SINO")
    if token.is_while():
        categorias.append("MIENTRAS")
    if token.is_for():
        categorias.append("PARA")
    if token.is_repeat():
        categorias.append("REPETIR")
    if token.is_end():
        categorias.append("CIERRE_FIN_SI")
    if token.is_endwhile():
        categorias.append("CIERRE_FIN_MIENTRAS")
    if token.is_endfor():
        categorias.append("CIERRE_FIN_PARA")
    if token.is_endrepeat():
        categorias.append("CIERRE_FIN_REPETIR")

    if token.is_operator():
        categorias.append("OPERADOR")
    if token.is_arithmetic_operator():
        categorias.append("OP_ARITMETICO")
    if token.is_comparison_operator():
        categorias.append("OP_COMPARACION")
    if token.is_logical_operator():
        categorias.append("OP_LOGICO")

    if token.is_delimiter():
        categorias.append("DELIMITADOR")
    if token.is_grouping():
        categorias.append("AGRUPACION")

    return categorias


def validar_integracion(tokens: list[Token]) -> None:
    """Verifica con aserciones que Scanner y Token clasifiquen cada caso requerido."""
    tokens_no_eof = [t for t in tokens if not t.is_eof() and t.type != TokenType.NUEVA_LINEA]

    # 1. Operadores aritméticos (+, -, *, /, %) y asignación (=)
    aritmeticos = [t.value for t in tokens_no_eof if t.is_arithmetic_operator()]
    for simbolo in ["+", "-", "*", "/", "%", "="]:
        assert simbolo in aritmeticos, f"Falta operador aritmético: {simbolo}"

    # 2. Operadores de comparación (==, !=, <, >, <=, >=)
    comparacion = [t.value for t in tokens_no_eof if t.is_comparison_operator()]
    for simbolo in ["==", "!=", "<", ">", "<=", ">="]:
        assert simbolo in comparacion, f"Falta operador de comparación: {simbolo}"

    # 3. Operadores lógicos (y, o, !)
    logicos = [t.value for t in tokens_no_eof if t.is_logical_operator()]
    for simbolo in ["y", "o", "!"]:
        assert simbolo in logicos, f"Falta operador lógico: {simbolo}"

    # 4. Delimitadores (,, ., ;, :)
    delimitadores = [t.value for t in tokens_no_eof if t.is_delimiter()]
    for simbolo in [",", ".", ";", ":"]:
        assert simbolo in delimitadores, f"Falta delimitador: {simbolo}"

    # 5. Símbolos de agrupación ((, ), {, }, [, ])
    agrupacion = [t.value for t in tokens_no_eof if t.is_grouping()]
    for simbolo in ["(", ")", "{", "}", "[", "]"]:
        assert simbolo in agrupacion, f"Falta símbolo de agrupación: {simbolo}"

    # 6. Palabras clave de cierre (fin_si, fin_mientras, fin_para, fin_repetir)
    assert any(t.is_end() and t.is_endif() and t.is_keyword() for t in tokens_no_eof), "Falta validación fin_si"
    assert any(t.is_endwhile() and t.is_keyword() for t in tokens_no_eof), "Falta validación fin_mientras"
    assert any(t.is_endfor() and t.is_keyword() for t in tokens_no_eof), "Falta validación fin_para"
    assert any(t.is_endrepeat() and t.is_keyword() for t in tokens_no_eof), "Falta validación fin_repetir"
    assert sum(1 for t in tokens_no_eof if t.is_closing_keyword()) == 4, "Deben existir exactamente 4 cierres"

    # 7. Fin de archivo
    assert tokens[-1].is_eof(), "El último token debe ser EOF"


def main():
    pseudocode = """// Prueba integral del analizador léxico
avanzar 100
girar 90
x = (10 + 5 - 2) * 3 / 2 % 4
lista = [1, 2, 3];
config = {norte: rojo};
distancia_total = x.real

si (x == 1 y x != 0) o !(x < 10 o x > 20) y (x <= 15 o x >= 5) entonces
    rotulo "Hola Mundo"
sino
    retroceder 50
fin_si

mientras x > 0
    x = x - 1
fin_mientras

para i = 1
    avanzar 10
fin_para

repetir 4
    derecha 90
fin_repetir
"""

    print("=== INICIANDO ANÁLISIS LÉXICO (SCANNER) ===")
    scanner = Scanner(pseudocode)
    tokens = scanner.scan_tokens()

    print("\n=== FLUJO DE TOKENS Y VALIDACIÓN EN CLASE TOKEN ===")
    for token in tokens:
        if token.type == TokenType.NUEVA_LINEA:
            continue
        categorias = clasificar_token(token)
        etiqueta = ", ".join(categorias) if categorias else "OTRO"
        print(f"{token}  -->  [{etiqueta}]")

    validar_integracion(tokens)

    print("\n=== RESUMEN DE VALIDACIONES ===")
    print(f"Total de tokens escaneados: {len(tokens)}")
    print("Operadores aritméticos detectados:", [t.value for t in tokens if t.is_arithmetic_operator()])
    print("Operadores de comparación detectados:", [t.value for t in tokens if t.is_comparison_operator()])
    print("Operadores lógicos detectados:", [t.value for t in tokens if t.is_logical_operator()])
    print("Delimitadores detectados:", [t.value for t in tokens if t.is_delimiter()])
    print("Símbolos de agrupación detectados:", [t.value for t in tokens if t.is_grouping()])
    print("Palabras clave de cierre detectadas:", [t.value for t in tokens if t.is_closing_keyword()])
    print("\nAnálisis léxico y validaciones de Token completados sin errores.")


if __name__ == "__main__":
    main()

