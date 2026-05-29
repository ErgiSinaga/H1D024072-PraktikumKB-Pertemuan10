import random
import matplotlib.pyplot as plt
import tkinter as tk
from tkinter import ttk, messagebox

ITEMS = [
    {"name": "Barang1", "profit": 10, "weight": 5},
    {"name": "Barang2", "profit": 20, "weight": 8},
    {"name": "Barang3", "profit": 30, "weight": 12},
    {"name": "Barang4", "profit": 15, "weight": 6},
    {"name": "Barang5", "profit": 25, "weight": 10},
]
MAX_WEIGHT = 20  
POP_SIZE       = 20
NUM_GENERATIONS = 100
CROSSOVER_RATE  = 0.8
MUTATION_RATE   = 0.1
TOURNAMENT_SIZE = 3   

def generate_chromosome():
    """Membuat kromosom acak (binary: 0=tidak diambil, 1=diambil)."""
    return [random.randint(0, 1) for _ in range(len(ITEMS))]


def fitness(chromosome):
    """
    Hitung fitness kromosom.
    Jika total berat melebihi kapasitas → fitness = 0 (solusi tidak valid).
    """
    total_profit = 0
    total_weight = 0
    for i, gene in enumerate(chromosome):
        if gene == 1:
            total_profit += ITEMS[i]["profit"]
            total_weight += ITEMS[i]["weight"]
    if total_weight > MAX_WEIGHT:
        return 0
    return total_profit


def tournament_selection(population, fitnesses):
    """
    Tournament Selection (TS):
    Pilih TOURNAMENT_SIZE individu secara acak, kembalikan yang terbaik.
    """
    candidates = random.sample(range(len(population)), TOURNAMENT_SIZE)
    best = max(candidates, key=lambda idx: fitnesses[idx])
    return population[best][:]


def uniform_crossover(parent1, parent2):
    """
    Uniform Crossover:
    Setiap gen dipilih secara acak dari salah satu orang tua (50/50).
    """
    if random.random() > CROSSOVER_RATE:
        return parent1[:], parent2[:]

    child1, child2 = [], []
    for g1, g2 in zip(parent1, parent2):
        if random.random() < 0.5:
            child1.append(g1)
            child2.append(g2)
        else:
            child1.append(g2)
            child2.append(g1)
    return child1, child2


def swap_mutation(chromosome):
    """
    Swap Mutation:
    Pilih dua posisi acak dan tukar nilainya (0↔1 atau tukar posisi).
    """
    chrom = chromosome[:]
    if random.random() < MUTATION_RATE:
        i, j = random.sample(range(len(chrom)), 2)
        chrom[i], chrom[j] = chrom[j], chrom[i]
    return chrom


def genetic_algorithm(log_callback=None):
    """Jalankan GA dan kembalikan (best_chromosome, best_fitness, history)."""

    population = [generate_chromosome() for _ in range(POP_SIZE)]
    best_fitness_history = []
    avg_fitness_history  = []
    best_chromosome = None
    best_fitness_val = -1

    for gen in range(NUM_GENERATIONS):
        fitnesses = [fitness(c) for c in population]

        max_fit = max(fitnesses)
        avg_fit = sum(fitnesses) / len(fitnesses)
        best_fitness_history.append(max_fit)
        avg_fitness_history.append(avg_fit)

        gen_best_idx = fitnesses.index(max_fit)
        if max_fit > best_fitness_val:
            best_fitness_val = max_fit
            best_chromosome  = population[gen_best_idx][:]

        if log_callback:
            log_callback(gen + 1, max_fit, avg_fit, best_chromosome)

        new_population = [population[gen_best_idx][:]]

        while len(new_population) < POP_SIZE:
            p1 = tournament_selection(population, fitnesses)
            p2 = tournament_selection(population, fitnesses)

            c1, c2 = uniform_crossover(p1, p2)

            c1 = swap_mutation(c1)
            c2 = swap_mutation(c2)

            new_population.append(c1)
            if len(new_population) < POP_SIZE:
                new_population.append(c2)

        population = new_population

    return best_chromosome, best_fitness_val, best_fitness_history, avg_fitness_history


def print_result(best_chromosome, best_fit):
    print("\n" + "="*50)
    print("  HASIL ALGORITMA GENETIKA - KNAPSACK PROBLEM")
    print("  NIM: H1D024072")
    print("="*50)
    print(f"  Seleksi  : Tournament Selection (TS)")
    print(f"  Crossover: Uniform Crossover")
    print(f"  Mutasi   : Swap Mutation")
    print("="*50)
    print(f"\n  Kapasitas Gudang : {MAX_WEIGHT}")
    print(f"  Keuntungan Maks  : {best_fit}")
    print("\n  Barang yang dipilih:")
    total_w = 0
    for i, gene in enumerate(best_chromosome):
        if gene == 1:
            item = ITEMS[i]
            print(f"    ✔ {item['name']:8s} | Untung: {item['profit']:4d} | Berat: {item['weight']:4d}")
            total_w += item["weight"]
    print(f"\n  Total Berat      : {total_w} / {MAX_WEIGHT}")
    print("="*50)


def plot_convergence(best_hist, avg_hist):
    fig, ax = plt.subplots(figsize=(10, 5))
    ax.plot(best_hist, label="Best Fitness",    color="#2ecc71", linewidth=2)
    ax.plot(avg_hist,  label="Average Fitness", color="#3498db", linewidth=2, linestyle="--")
    ax.set_title("Konvergensi Algoritma Genetika - Knapsack Problem\nNIM: H1D024072", fontsize=13, fontweight="bold")
    ax.set_xlabel("Generasi")
    ax.set_ylabel("Fitness (Total Keuntungan)")
    ax.legend()
    ax.grid(True, alpha=0.3)
    plt.tight_layout()
    plt.savefig("konvergensi_ga.png", dpi=150)
    plt.show()

class GeneticAlgorithmGUI:
    def __init__(self, root):
        self.root = root
        self.root.title("Algoritma Genetika - Knapsack Problem | H1D024072")
        self.root.geometry("780x680")
        self.root.configure(bg="#1a1a2e")
        self._build_ui()

    def _build_ui(self):
        BG  = "#1a1a2e"
        CARD = "#16213e"
        ACC = "#0f3460"
        GRN = "#2ecc71"
        WH  = "#e0e0e0"
        YLW = "#f1c40f"

        # ── Header ──
        hdr = tk.Frame(self.root, bg="#0f3460", pady=12)
        hdr.pack(fill="x")
        tk.Label(hdr, text="🧬  ALGORITMA GENETIKA — KNAPSACK PROBLEM",
                 font=("Courier New", 14, "bold"), fg=YLW, bg="#0f3460").pack()
        tk.Label(hdr, text="NIM: H1D024072  |  TS  •  Uniform Crossover  •  Swap Mutation",
                 font=("Courier New", 9), fg=WH, bg="#0f3460").pack()

        pframe = tk.LabelFrame(self.root, text=" ⚙ Parameter ", font=("Courier New", 10, "bold"),
                               fg=GRN, bg=CARD, bd=2, relief="groove")
        pframe.pack(fill="x", padx=14, pady=(10, 4))

        params = [
            ("Ukuran Populasi", POP_SIZE),
            ("Jumlah Generasi", NUM_GENERATIONS),
            ("Crossover Rate", CROSSOVER_RATE),
            ("Mutation Rate", MUTATION_RATE),
            ("Tournament Size", TOURNAMENT_SIZE),
            ("Kapasitas Gudang", MAX_WEIGHT),
        ]
        for col, (label, val) in enumerate(params):
            f = tk.Frame(pframe, bg=CARD)
            f.grid(row=0, column=col, padx=10, pady=6)
            tk.Label(f, text=label, font=("Courier New", 8), fg="#aaa", bg=CARD).pack()
            tk.Label(f, text=str(val), font=("Courier New", 11, "bold"), fg=YLW, bg=CARD).pack()

        iframe = tk.LabelFrame(self.root, text=" 📦 Data Barang ", font=("Courier New", 10, "bold"),
                               fg=GRN, bg=CARD, bd=2, relief="groove")
        iframe.pack(fill="x", padx=14, pady=4)

        cols = ("Barang", "Keuntungan", "Ukuran/Berat")
        tree = ttk.Treeview(iframe, columns=cols, show="headings", height=5)
        style = ttk.Style()
        style.theme_use("clam")
        style.configure("Treeview", background=ACC, foreground=WH,
                        fieldbackground=ACC, font=("Courier New", 9))
        style.configure("Treeview.Heading", background="#0f3460",
                        foreground=YLW, font=("Courier New", 9, "bold"))
        for c in cols:
            tree.heading(c, text=c)
            tree.column(c, anchor="center", width=180)
        for item in ITEMS:
            tree.insert("", "end", values=(item["name"], item["profit"], item["weight"]))
        tree.pack(fill="x", padx=8, pady=6)

        tk.Button(self.root, text="▶  JALANKAN ALGORITMA GENETIKA",
                  font=("Courier New", 11, "bold"), bg=GRN, fg="#000",
                  activebackground="#27ae60", cursor="hand2",
                  command=self._run_ga, relief="flat", pady=8).pack(pady=10, ipadx=20)

        lframe = tk.LabelFrame(self.root, text=" 📋 Log Proses ", font=("Courier New", 10, "bold"),
                               fg=GRN, bg=CARD, bd=2, relief="groove")
        lframe.pack(fill="both", expand=True, padx=14, pady=(0, 4))

        self.log_text = tk.Text(lframe, bg="#0d0d1a", fg="#00ff88",
                                font=("Courier New", 9), state="disabled",
                                insertbackground="white", relief="flat")
        sb = tk.Scrollbar(lframe, command=self.log_text.yview)
        self.log_text.configure(yscrollcommand=sb.set)
        sb.pack(side="right", fill="y")
        self.log_text.pack(fill="both", expand=True, padx=4, pady=4)

        self.res_frame = tk.LabelFrame(self.root, text=" 🏆 Hasil Terbaik ", font=("Courier New", 10, "bold"),
                                       fg=YLW, bg=CARD, bd=2, relief="groove")
        self.res_frame.pack(fill="x", padx=14, pady=(0, 10))
        self.res_label = tk.Label(self.res_frame, text="Belum dijalankan.",
                                  font=("Courier New", 10), fg=WH, bg=CARD, justify="left")
        self.res_label.pack(padx=10, pady=6, anchor="w")

    def _log(self, msg):
        self.log_text.configure(state="normal")
        self.log_text.insert("end", msg + "\n")
        self.log_text.see("end")
        self.log_text.configure(state="disabled")
        self.root.update_idletasks()

    def _run_ga(self):
        self.log_text.configure(state="normal")
        self.log_text.delete("1.0", "end")
        self.log_text.configure(state="disabled")
        self._log("="*55)
        self._log("  Memulai Algoritma Genetika...")
        self._log(f"  Seleksi  : Tournament Selection (TS)")
        self._log(f"  Crossover: Uniform Crossover")
        self._log(f"  Mutasi   : Swap Mutation")
        self._log("="*55)

        log_every = max(1, NUM_GENERATIONS // 20)

        def log_cb(gen, best_f, avg_f, chrom):
            if gen % log_every == 0 or gen == NUM_GENERATIONS:
                self._log(f"  Gen {gen:3d} | Best: {best_f:5d} | Avg: {avg_f:7.2f} | Kromosom: {chrom}")

        best_chrom, best_fit, best_hist, avg_hist = genetic_algorithm(log_callback=log_cb)

        selected = [ITEMS[i]["name"] for i, g in enumerate(best_chrom) if g == 1]
        total_w  = sum(ITEMS[i]["weight"] for i, g in enumerate(best_chrom) if g == 1)
        result_txt = (
            f"Keuntungan Maksimal : {best_fit}\n"
            f"Total Berat         : {total_w} / {MAX_WEIGHT}\n"
            f"Barang Dipilih      : {', '.join(selected) if selected else 'Tidak ada'}\n"
            f"Kromosom Terbaik    : {best_chrom}"
        )
        self.res_label.config(text=result_txt)
        self._log("\n" + "="*55)
        self._log("  HASIL AKHIR")
        self._log("="*55)
        self._log(result_txt)

        print_result(best_chrom, best_fit)
        plot_convergence(best_hist, avg_hist)

if __name__ == "__main__":
    root = tk.Tk()
    app = GeneticAlgorithmGUI(root)
    root.mainloop()