import csv
import random
import time
import tracemalloc


# 1. VERSIÓN A: Recursiva directa (sin memorización)
def lcs_recursiva(a: str, b: str) -> str:
    def _rec(i: int, j: int) -> str:
        if i == 0 or j == 0:
            return ""
        if a[i - 1] == b[j - 1]:
            return _rec(i - 1, j - 1) + a[i - 1]
        s1 = _rec(i - 1, j)
        s2 = _rec(i, j - 1)
        return s1 if len(s1) >= len(s2) else s2

    return _rec(len(a), len(b))


# 2. VERSIÓN B: Divide y conquista de Hirschberg
def _ultima_fila(a: str, b: str) -> list[int]:
    n = len(b)
    prev = [0] * (n + 1)
    curr = [0] * (n + 1)
    for ch in a:
        for j in range(1, n + 1):
            if ch == b[j - 1]:
                curr[j] = prev[j - 1] + 1
            else:
                curr[j] = prev[j] if prev[j] >= curr[j - 1] else curr[j - 1]
        prev, curr = curr, prev
    return prev


def lcs_hirschberg(a: str, b: str) -> str:
    m, n = len(a), len(b)
    if m == 0 or n == 0:
        return ""
    if m == 1:
        return a if a in b else ""
    if n == 1:
        return b if b in a else ""

    mid = m // 2
    l1 = _ultima_fila(a[:mid], b)
    l2 = _ultima_fila(a[mid:][::-1], b[::-1])
    k = max(range(n + 1), key=lambda idx: l1[idx] + l2[n - idx])

    return lcs_hirschberg(a[:mid], b[:k]) + lcs_hirschberg(a[mid:], b[k:])


# 3. VERSIÓN C: Programación dinámica tabular
def lcs_dp_tabular(a: str, b: str) -> str:
    m, n = len(a), len(b)
    L = [[0] * (n + 1) for _ in range(m + 1)]

    for i in range(1, m + 1):
        for j in range(1, n + 1):
            if a[i - 1] == b[j - 1]:
                L[i][j] = L[i - 1][j - 1] + 1
            else:
                L[i][j] = max(L[i - 1][j], L[i][j - 1])

    i, j = m, n
    res = []
    while i > 0 and j > 0:
        if a[i - 1] == b[j - 1]:
            res.append(a[i - 1])
            i -= 1
            j -= 1
        elif L[i - 1][j] >= L[i][j - 1]:
            i -= 1
        else:
            j -= 1

    return "".join(reversed(res))


# --- TESTS Y BENCHMARK ---
def verificar_tests():
    # Caso pequeño con las 3 versiones
    assert len(lcs_recursiva("ABCBDAB", "BDCABA")) == 4
    assert len(lcs_hirschberg("ABCBDAB", "BDCABA")) == 4
    assert len(lcs_dp_tabular("ABCBDAB", "BDCABA")) == 4

    a_t3 = "ACCGGTCGAGTGCGCGGAAGCCGGCCGAA"
    b_t3 = "GTCGTTCGGAATGCCGTTGCTCTGTAAA"
    esperado = "GTCGTCGGAAGCCGGCCGAA"
    assert lcs_hirschberg(a_t3, b_t3) == esperado
    assert lcs_dp_tabular(a_t3, b_t3) == esperado
    print("Tests superados correctamente.\n")


def medir(func, a: str, b: str) -> tuple[str, float, float]:
    tracemalloc.start()
    t0 = time.process_time()
    res = func(a, b)
    t1 = time.process_time()
    _, peak = tracemalloc.get_traced_memory()
    tracemalloc.stop()
    return res, (t1 - t0) * 1000.0, peak / 1024.0


def ejecutar_benchmark(tamanos=(10, 16, 100, 500, 1000, 2500)) -> list[dict]:
    rng = random.Random(42)
    resultados = []

    for n in tamanos:
        a = "".join(rng.choice("ACGT") for _ in range(n))
        b = "".join(rng.choice("ACGT") for _ in range(n))

        # Versión A solo hasta n=16 (a partir de ahí tarda minutos/horas)
        if n <= 16:
            _, t_a, m_a = medir(lcs_recursiva, a, b)
            t_a, m_a = round(t_a, 3), round(m_a, 2)
        else:
            t_a, m_a = "Timeout", "Timeout"

        lcs_b, t_b, m_b = medir(lcs_hirschberg, a, b)
        lcs_c, t_c, m_c = medir(lcs_dp_tabular, a, b)
        assert len(lcs_b) == len(lcs_c)

        fila = {
            "n": n,
            "lcs_len": len(lcs_c),
            "rec_ms": t_a,
            "rec_kb": m_a,
            "hir_ms": round(t_b, 3),
            "hir_kb": round(m_b, 2),
            "dp_ms": round(t_c, 3),
            "dp_kb": round(m_c, 2),
        }
        resultados.append(fila)
        print(fila)

    with open("resultados.csv", "w", newline="", encoding="utf-8") as f:
        writer = csv.DictWriter(f, fieldnames=resultados[0].keys())
        writer.writeheader()
        writer.writerows(resultados)

    return resultados


if __name__ == "__main__":
    verificar_tests()
    ejecutar_benchmark()