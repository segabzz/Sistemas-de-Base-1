import sys
from Scanner import Scanner
from error_handler import ErrorHandler
from error_reporter import ErrorReporter


def ejecutar_analisis(code: str, titulo: str) -> ErrorHandler:
    print(f"\n==================== {titulo} ====================")
    print("--- INICIANDO ANÁLISIS LÉXICO ---")

    # 1. Instanciar el manejador de errores
    error_handler = ErrorHandler()

    # 2. Instanciar el Scanner pasando el error_handler
    scanner = Scanner(code, error_handler)

    # 3. Escanear tokens
    tokens = scanner.scan_tokens()

    # 4. Mostrar tokens reconocidos
    print("\n=== TOKENS GENERADOS ===")
    for token in tokens:
        print(token)

    # 5. Imprimir errores y advertencias formateados con contexto de código
    ErrorReporter.print_errors(
        error_handler.errores,
        error_handler.warnings,
        source_code=code,
    )

    # 6. Resumen de estado
    if error_handler.has_errores:
        print("\n⚠️  El análisis léxico encontró errores. La ejecución posterior se ha detenido.")
    else:
        print("\n✅ Análisis léxico completado sin errores.")

    return error_handler


def main():
    if hasattr(sys.stdout, "reconfigure"):
        sys.stdout.reconfigure(encoding="utf-8", errors="replace")

    codigo_con_errores = (
        "// Caso 1: Código con anomalías léxicas\n"
        "avanzar 100\n"
        "\tx = 10 @ 2\n"
        "si x > 5 $ entonces\n"
        "\trotulo \"Hola Mundo\n"
    )

    codigo_valido = (
        "// Caso 2: Código válido sin errores\n"
        "avanzar 100\n"
        "girar 90\n"
        "si verdadero entonces\n"
        "\trotulo \"Hola Mundo\"\n"
        "fin_si\n"
    )

    handler_errores = ejecutar_analisis(codigo_con_errores, "PRUEBA CON ERRORES LÉXICOS")
    assert handler_errores.has_errores is True
    assert handler_errores.get_error_count() == 3

    handler_valido = ejecutar_analisis(codigo_valido, "PRUEBA SIN ERRORES")
    assert handler_valido.has_errores is False
    assert handler_valido.get_error_count() == 0


if __name__ == "__main__":
    main()
