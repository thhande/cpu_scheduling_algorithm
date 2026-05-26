from tabulate import tabulate


def fcfs(processes):
    """
    First Come First Served (FCFS) Scheduling
    processes: list of dict {id, at (arrival time), bt (burst time)}
    """
    procs = sorted(processes, key=lambda p: (p["at"], p["id"]))
    time = 0
    results = []

    for p in procs:
        if time < p["at"]:
            time = p["at"]
        start = time
        finish = time + p["bt"]
        wt = start - p["at"]
        tat = finish - p["at"]
        results.append({
            "id": p["id"],
            "at": p["at"],
            "bt": p["bt"],
            "start": start,
            "finish": finish,
            "wt": wt,
            "tat": tat,
        })
        time = finish

    return sorted(results, key=lambda r: r["id"])


def sjf(processes):
    """
    Shortest Job First (SJF) Non-preemptive Scheduling
    processes: list of dict {id, at (arrival time), bt (burst time)}
    """
    procs = [p.copy() for p in processes]
    for p in procs:
        p["done"] = False

    time = 0
    results = []
    completed = 0
    n = len(procs)

    while completed < n:
        available = [p for p in procs if not p["done"] and p["at"] <= time]

        if not available:
            time += 1
            continue

        # Pick process with shortest burst time; tie-break by arrival time then id
        p = min(available, key=lambda x: (x["bt"], x["at"], x["id"]))

        start = time
        finish = time + p["bt"]
        wt = start - p["at"]
        tat = finish - p["at"]
        results.append({
            "id": p["id"],
            "at": p["at"],
            "bt": p["bt"],
            "start": start,
            "finish": finish,
            "wt": wt,
            "tat": tat,
        })
        p["done"] = True
        time = finish
        completed += 1

    return sorted(results, key=lambda r: r["id"])


def print_gantt(results, title="Gantt Chart"):
    order = sorted(results, key=lambda r: r["start"])
    bar = ""
    timeline = ""
    prev = order[0]["start"]

    if prev > 0:
        bar += f"| {'idle':^{prev * 2}} "
        timeline += f"{0:<{prev * 2 + 1}}"

    for r in order:
        width = max(r["bt"] * 2, len(r["id"]) + 2)
        bar += f"| {r['id']:^{width}} "
        timeline += f"{r['start']:<{width + 2}}"

    bar += "|"
    last = order[-1]["finish"]
    timeline += str(last)

    print(f"\n  {title}")
    print("  " + "-" * len(bar))
    print("  " + bar)
    print("  " + "-" * len(bar))
    print("  " + timeline)


def print_results(results, algo_name):
    print(f"\n{'=' * 55}")
    print(f"  Thuật toán: {algo_name}")
    print(f"{'=' * 55}")

    print_gantt(results, "Gantt Chart")

    headers = ["Tiến trình", "AT", "BT", "Start", "Finish", "WT", "TAT"]
    rows = [[r["id"], r["at"], r["bt"], r["start"], r["finish"], r["wt"], r["tat"]]
            for r in results]

    avg_wt = sum(r["wt"] for r in results) / len(results)
    avg_tat = sum(r["tat"] for r in results) / len(results)
    rows.append(["---"] * 5 + [f"{avg_wt:.2f}", f"{avg_tat:.2f}"])

    print()
    try:
        print(tabulate(rows, headers=headers, tablefmt="rounded_outline"))
    except Exception:
        # fallback nếu không có tabulate
        col_w = [max(len(str(r[i])) for r in rows + [headers]) for i in range(len(headers))]
        fmt = "  " + "  ".join(f"{{:<{w}}}" for w in col_w)
        print(fmt.format(*headers))
        print("  " + "  ".join("-" * w for w in col_w))
        for row in rows:
            print(fmt.format(*row))

    print(f"\n  Avg Waiting Time    : {avg_wt:.2f}")
    print(f"  Avg Turnaround Time : {avg_tat:.2f}")


def input_processes():
    processes = []
    print("\nNhập danh sách tiến trình (gõ 'xong' để dừng):")
    i = 1
    while True:
        pid = input(f"  Tên tiến trình [{i}] (Enter = P{i}, 'xong' để dừng): ").strip()
        if pid.lower() == "xong":
            break
        if pid == "":
            pid = f"P{i}"
        try:
            at = int(input(f"  Thời điểm đến (AT) của {pid}: "))
            bt = int(input(f"  Thời gian CPU (BT) của {pid}: "))
            if bt <= 0:
                print("  BT phải > 0, thử lại.")
                continue
            processes.append({"id": pid, "at": at, "bt": bt})
            i += 1
        except ValueError:
            print("  Vui lòng nhập số nguyên.")
    return processes


def demo():
    """Chạy demo với dữ liệu mẫu sẵn"""
    processes = [
        {"id": "P1", "at": 0, "bt": 5},
        {"id": "P2", "at": 1, "bt": 3},
        {"id": "P3", "at": 2, "bt": 8},
        {"id": "P4", "at": 3, "bt": 2},
    ]

    print("\nDữ liệu mẫu:")
    for p in processes:
        print(f"  {p['id']}  AT={p['at']}  BT={p['bt']}")

    print_results(fcfs(processes), "FCFS (First Come First Served)")
    print_results(sjf(processes), "SJF Non-preemptive (Shortest Job First)")


def main():
    print("╔══════════════════════════════════════════╗")
    print("║   CPU Scheduling: FCFS & SJF             ║")
    print("╚══════════════════════════════════════════╝")
    print("\n1. Chạy demo (dữ liệu mẫu)")
    print("2. Nhập dữ liệu thủ công")

    choice = input("\nChọn (1/2): ").strip()

    if choice == "2":
        processes = input_processes()
        if not processes:
            print("Không có tiến trình nào được nhập.")
            return
    else:
        demo()
        return

    print("\nChọn thuật toán:")
    print("1. FCFS")
    print("2. SJF")
    print("3. Cả hai")
    algo = input("Chọn (1/2/3): ").strip()

    if algo in ("1", "3"):
        print_results(fcfs(processes), "FCFS (First Come First Served)")
    if algo in ("2", "3"):
        print_results(sjf(processes), "SJF Non-preemptive (Shortest Job First)")


if __name__ == "__main__":
    main()
