import random
import time
import matplotlib.pyplot as plt
import seaborn as sns
import pandas as pd

# --- Algoritmo de fuerza bruta ---
def max_subarray_bruteforce(arr):
    max_sum = float("-inf")
    inicio = 0
    fin = 0

    for i in range(len(arr)):
        suma_actual = 0
        for j in range(i, len(arr)):
            suma_actual += arr[j]
            if suma_actual > max_sum:
                max_sum = suma_actual
                inicio = i
                fin = j

    return inicio, fin, max_sum


# --- Algoritmo divide y venceras ---
def max_crossing_subarray(arr, low, mid, high):
    left_sum = float("-inf")
    suma = 0
    max_left = mid

    for i in range(mid, low - 1, -1):
        suma += arr[i]
        if suma > left_sum:
            left_sum = suma
            max_left = i

    right_sum = float("-inf")
    suma = 0
    max_right = mid + 1

    for j in range(mid + 1, high + 1):
        suma += arr[j]
        if suma > right_sum:
            right_sum = suma
            max_right = j

    return max_left, max_right, left_sum + right_sum


def max_subarray_divide_conquer(arr, low, high):
    if low == high:
        return low, high, arr[low]

    mid = (low + high) // 2

    left_low, left_high, left_sum = max_subarray_divide_conquer(arr, low, mid)
    right_low, right_high, right_sum = max_subarray_divide_conquer(arr, mid + 1, high)
    cross_low, cross_high, cross_sum = max_crossing_subarray(arr, low, mid, high)

    if left_sum >= right_sum and left_sum >= cross_sum:
        return left_low, left_high, left_sum
    elif right_sum >= left_sum and right_sum >= cross_sum:
        return right_low, right_high, right_sum
    else:
        return cross_low, cross_high, cross_sum


# --- Medicion de tiempos ---
def medir_tiempo(n, repeticiones=5):
    tiempos_dc = []
    tiempos_fb = []

    for _ in range(repeticiones):
        arr = [random.randint(-100, 100) for _ in range(n)]

        t0 = time.perf_counter()
        max_subarray_divide_conquer(arr, 0, len(arr) - 1)
        tiempos_dc.append(time.perf_counter() - t0)

        t0 = time.perf_counter()
        max_subarray_bruteforce(arr)
        tiempos_fb.append(time.perf_counter() - t0)

    return sum(tiempos_dc) / repeticiones, sum(tiempos_fb) / repeticiones


if __name__ == "__main__":
    tamanios = [10, 50, 100, 200, 500, 1000]
    tiempos_divide_conquista = []
    tiempos_fuerza_bruta = []
    diferencias_porcentuales = []

    print(
        f"{'n':>6}  {'Divide y venceras (s)':>22}  {'Fuerza bruta (s)':>18}  {'Dif. % FB vs DyV':>17}"
    )
    print("-" * 73)

    df = []
    for n in tamanios:
        t_dc, t_fb = medir_tiempo(n)
        dif_pct = ((t_fb - t_dc) / t_dc) * 100 if t_dc > 0 else 0.0
        tiempos_divide_conquista.append(t_dc)
        tiempos_fuerza_bruta.append(t_fb)
        diferencias_porcentuales.append(dif_pct)
        print(f"{n:>6}  {t_dc:>22.6f}  {t_fb:>18.6f}  {dif_pct:>16.2f}%")
        df.append(
            {
                "n": n,
                "Divide y venceras (s)": t_dc,
                "Fuerza bruta (s)": t_fb,
                "Dif. % FB vs DyV": dif_pct,
            }
        )
    
    df = pd.DataFrame(df)
    df.to_excel("tiempos_ejercicio3.xlsx", index=False)

    plt.figure(figsize=(9, 5))
    sns.lineplot(x=tamanios, y=tiempos_divide_conquista, marker="o", label="Divide y venceras")
    sns.lineplot(x=tamanios, y=tiempos_fuerza_bruta, marker="s", label="Fuerza bruta")
    plt.xlabel("Tamanio de entrada (n)")
    plt.ylabel("Tiempo de ejecucion (s)")
    plt.title("Comparacion: Subarreglo maximo - Fuerza bruta vs Divide y venceras")
    plt.legend()
    plt.grid(True)
    plt.tight_layout()
    plt.savefig("grafica_ejercicio3.png", dpi=150)
    plt.show()
