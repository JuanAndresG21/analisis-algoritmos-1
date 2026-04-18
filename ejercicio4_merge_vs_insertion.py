import random
import time
import matplotlib.pyplot as plt
import seaborn as sns
import pandas as pd

# --- Merge Sort ---
def merge(left, right):
    result = []
    i = 0
    j = 0

    while i < len(left) and j < len(right):
        if left[i] <= right[j]:
            result.append(left[i])
            i += 1
        else:
            result.append(right[j])
            j += 1

    result.extend(left[i:])
    result.extend(right[j:])
    return result


def merge_sort(arr):
    if len(arr) <= 1:
        return arr

    mid = len(arr) // 2
    left = merge_sort(arr[:mid])
    right = merge_sort(arr[mid:])
    return merge(left, right)


# --- Insertion Sort ---
def insertion_sort(arr):
    arr = arr[:]
    for i in range(1, len(arr)):
        clave = arr[i]
        j = i - 1
        while j >= 0 and arr[j] > clave:
            arr[j + 1] = arr[j]
            j -= 1
        arr[j + 1] = clave
    return arr


# --- Medicion de tiempos ---
def medir_tiempo(n, repeticiones=5):
    tiempos_ms = []
    tiempos_is = []

    for _ in range(repeticiones):
        arr = [random.randint(0, 10000) for _ in range(n)]

        t0 = time.perf_counter()
        merge_sort(arr)
        tiempos_ms.append(time.perf_counter() - t0)

        t0 = time.perf_counter()
        insertion_sort(arr)
        tiempos_is.append(time.perf_counter() - t0)

    return sum(tiempos_ms) / repeticiones, sum(tiempos_is) / repeticiones


if __name__ == "__main__":
    tamanios = [10, 50, 100, 500, 1000, 5000]
    tiempos_merge = []
    tiempos_insertion = []
    diferencias_porcentuales = []

    print(
        f"{'n':>6}  {'Merge Sort (s)':>16}  {'Insertion Sort (s)':>20}  {'Dif. % IS vs MS':>16}"
    )
    print("-" * 66)

    df = []
    for n in tamanios:
        t_ms, t_is = medir_tiempo(n)
        dif_pct = ((t_is - t_ms) / t_ms) * 100 if t_ms > 0 else 0.0
        tiempos_merge.append(t_ms)
        tiempos_insertion.append(t_is)
        diferencias_porcentuales.append(dif_pct)
        print(f"{n:>6}  {t_ms:>16.6f}  {t_is:>20.6f}  {dif_pct:>15.2f}%")
        df.append(
            {
                "n": n,
                "Merge Sort (s)": t_ms,
                "Insertion Sort (s)": t_is,
                "Dif. % IS vs MS": dif_pct,
            }
        )
    
    df = pd.DataFrame(df)
    df.to_excel("tiempos_ejercicio4.xlsx", index=False)

    plt.figure(figsize=(9, 5))
    sns.lineplot(x=tamanios, y=tiempos_merge, marker="o", label="Merge Sort")
    sns.lineplot(x=tamanios, y=tiempos_insertion, marker="s", label="Insertion Sort")
    plt.xlabel("Tamanio de entrada (n)")
    plt.ylabel("Tiempo de ejecucion (s)")
    plt.title("Comparacion: Merge Sort vs Insertion Sort")
    plt.legend()
    plt.grid(True)
    plt.tight_layout()
    plt.savefig("grafica_ejercicio4.png", dpi=150)
    plt.show()
