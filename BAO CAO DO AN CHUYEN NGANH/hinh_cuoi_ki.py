"""Vẽ hình cho báo cáo cuối kì (số liệu chép từ docs/thesis/06–12 và ml/reports/, không đọc dữ liệu thô).

Chạy:  python3 hinh_cuoi_ki.py   → hinh_cuoi_ki/*.png
Kiến trúc hai tầng dùng lại hinh_giua_ki/kien_truc.png.
"""
from pathlib import Path

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import FancyBboxPatch

from hinh_giua_ki import EDGE, INK, MUTED, NEUTRAL, TIER1, TIER2, arrow, box, use_times

HERE = Path(__file__).resolve().parent
OUT = HERE / "hinh_cuoi_ki"
DPI = 200
BLUE = "#2f80ed"
ORANGE = "#d9622b"
GRAY = "#9aa5b1"
GRID = "#e4e7eb"


def clean_axes(ax, grid_axis="y"):
    for spine in ("top", "right"):
        ax.spines[spine].set_visible(False)
    ax.grid(axis=grid_axis, color=GRID, lw=0.6)
    ax.set_axisbelow(True)


def save(fig, name):
    fig.savefig(OUT / name, dpi=DPI, bbox_inches="tight")
    plt.close(fig)


def vn(x, fmt="{:.1f}"):
    return fmt.format(x).replace(".", ",")


# ---------- chương 3: bộ thu thập theo giờ ----------

def draw_collector() -> None:
    fig, ax = plt.subplots(figsize=(10, 2.4))
    ax.set_xlim(0, 12.9)
    ax.set_ylim(0.1, 2.7)
    ax.axis("off")
    steps = [
        ("queryEvents", ["sự kiện mở/đóng app,", "tắt màn hình, tắt máy"], NEUTRAL),
        ("Ghép khoảng", ["khoảng ứng dụng ở", "tiền cảnh [đầu, cuối)"], NEUTRAL),
        ("Cắt theo giờ", ["ranh giới giờ UTC", "(trùng giờ VN)"], TIER1),
        ("Cộng dồn", ["(giờ, ứng dụng) →", "số giây, số lần mở"], TIER1),
        ("Gửi theo đợt", ["giá trị tuyệt đối,", "server ghi đè"], TIER2),
    ]
    w, gap = 2.1, 0.55
    for i, (title, lines, fill) in enumerate(steps):
        x = 0.1 + i * (w + gap)
        box(ax, x, 0.9, w, 1.6, title, lines, fill)
        if i:
            arrow(ax, (x - gap, 1.7), (x, 1.7))
    ax.text(6.45, 0.35, "Worker Kotlin chạy 30 phút/lần khi có mạng; tầng 1 chạy ngay sau bước cuối",
            ha="center", fontsize=10, color=MUTED)
    save(fig, "thu_thap.png")


# ---------- chương 5: M1 ----------

M1_MAE = {  # bộ dữ liệu -> [(mô hình, MAE)] theo ml/reports/m1_round2.md
    "Mô phỏng (trẻ em)": [("XGBoost", 32.9), ("LSTM", 36.8), ("Prophet", 37.4), ("MA7", 52.3),
                          ("Seasonal naive", 51.4), ("Naive", 68.6)],
    "LiveLab": [("XGBoost", 50.3), ("LSTM", 50.0), ("Prophet", 54.8), ("MA7", 53.2),
                ("Seasonal naive", 67.1), ("Naive", 66.4)],
    "LSApp": [("XGBoost", 85.6), ("LSTM", 80.2), ("Prophet", 85.8), ("MA7", 81.4),
              ("Seasonal naive", 103.8), ("Naive", 103.7)],
    "StudentLife": [("XGBoost", 148.4), ("LSTM", 142.3), ("Prophet", 168.0), ("MA7", 148.0),
                    ("Seasonal naive", 184.5), ("Naive", 184.9)],
}


def draw_m1_mae() -> None:
    fig, axes = plt.subplots(1, 4, figsize=(11, 3.4))
    for ax, (name, rows) in zip(axes, M1_MAE.items()):
        labels = [r[0] for r in rows]
        values = [r[1] for r in rows]
        colors = [BLUE if lab in ("XGBoost", "LSTM", "Prophet") else GRAY for lab in labels]
        ys = list(range(len(rows)))[::-1]
        bars = ax.barh(ys, values, color=colors, height=0.62)
        for bar, val in zip(bars, values):
            ax.text(bar.get_width() + max(values) * 0.02, bar.get_y() + bar.get_height() / 2,
                    vn(val), va="center", fontsize=9, color=INK)
        ax.set_yticks(ys)
        ax.set_yticklabels(labels if ax is axes[0] else [""] * len(rows), fontsize=9.5)
        ax.set_title(name, fontsize=10.5)
        ax.set_xlim(0, max(values) * 1.3)
        ax.tick_params(axis="x", labelsize=8.5)
        clean_axes(ax, "x")
    fig.supxlabel("MAE (phút/ngày, càng thấp càng tốt)", fontsize=10)
    handles = [plt.Rectangle((0, 0), 1, 1, color=BLUE), plt.Rectangle((0, 0), 1, 1, color=GRAY)]
    fig.legend(handles, ["Mô hình học máy", "Mô hình cơ sở"], loc="upper center", ncol=2, frameon=False,
               bbox_to_anchor=(0.5, 1.07), fontsize=9.5)
    fig.tight_layout()
    save(fig, "m1_mae.png")


RELIABILITY = [  # (xác suất dự đoán TB, tỷ lệ thực tế, số ngày) — xgb_clf_platt_clip, m1_round2.md
    (0.109, 0.114, 1401), (0.302, 0.305, 1783), (0.492, 0.501, 2815), (0.717, 0.716, 1856),
    (0.921, 0.922, 5083),
]


def draw_reliability() -> None:
    fig, ax = plt.subplots(figsize=(5.2, 4.4))
    ax.plot([0, 1], [0, 1], ls="--", color=GRAY, lw=1.2, label="Hiệu chỉnh hoàn hảo")
    ax.plot([r[0] for r in RELIABILITY], [r[1] for r in RELIABILITY], color=BLUE, lw=2, marker="o",
            markersize=8, label="Gói M1 (Platt + kẹp)")
    for x, y, n in RELIABILITY:
        ax.annotate(f"{n:,} ngày".replace(",", "."), (x, y), textcoords="offset points", xytext=(8, -12),
                    fontsize=8.5, color=MUTED)
    ax.set_xlabel("Xác suất dự đoán \"dùng hết giờ\"")
    ax.set_ylabel("Tỷ lệ dùng hết giờ thực tế")
    ax.set_xlim(0, 1)
    ax.set_ylim(0, 1)
    ax.legend(frameon=False, fontsize=9.5, loc="upper left")
    clean_axes(ax, "both")
    save(fig, "m1_tin_cay.png")


# ---------- chương 5: M2 ----------

M2_HOUR = [("z-score", 0.61, 0.54, 0.69), ("Isolation Forest", 0.59, 0.53, 0.66),
           ("Luật tầng 1", 0.54, 0.47, 0.61), ("Autoencoder", 0.36, 0.30, 0.43)]
M2_DAY = [("DBSCAN", 0.767, 0.711, 0.820), ("Isolation Forest", 0.649, None, None),
          ("Autoencoder", 0.51, 0.47, 0.55), ("Luật tầng 1", 0.18, 0.15, 0.22),
          ("z-score", 0.13, 0.11, 0.16)]


def draw_m2_prauc() -> None:
    fig, axes = plt.subplots(1, 2, figsize=(10, 3.4), sharex=True)
    for ax, (title, rows) in zip(axes, (("Mức giờ", M2_HOUR), ("Mức ngày", M2_DAY))):
        ys = list(range(len(rows)))[::-1]
        for y, (name, val, lo, hi) in zip(ys, rows):
            ax.barh(y, val, color=BLUE if y == ys[0] else GRAY, height=0.6)
            if lo is not None:
                ax.errorbar(val, y, xerr=[[val - lo], [hi - val]], color=INK, lw=1, capsize=3)
            ax.text((hi or val) + 0.02, y, vn(val, "{:.2f}"), va="center", fontsize=9)
        ax.set_yticks(ys)
        ax.set_yticklabels([r[0] for r in rows], fontsize=9.5)
        ax.set_title(title, fontsize=10.5)
        ax.set_xlim(0, 1)
        clean_axes(ax, "x")
    fig.supxlabel("PR-AUC (thanh lỗi: KTC 95% bootstrap theo trẻ, nếu có)", fontsize=10)
    fig.tight_layout()
    save(fig, "m2_prauc.png")


# ---------- chương 6: RQ4 ----------

def draw_latency() -> None:
    """Hộp p25–p75, vạch trung vị, râu tới p90 (cận trên, tính từ đầu giờ / đầu ngày)."""
    rows = [  # (nhãn, p25, trung vị, p75, p90) — phút
        ("Tầng 1 (n = 38)", 44, 64, 123, 150),
        ("Tầng 2 (n = 6)", 52.7 * 60, 52.8 * 60, 53.4 * 60, 55.1 * 60),
    ]
    fig, ax = plt.subplots(figsize=(8.5, 2.6))
    for y, (_, p25, med, p75, p90) in zip((1, 0), rows):
        color = BLUE if y else ORANGE
        ax.barh(y, p75 - p25, left=p25, height=0.42, color=color, alpha=0.35, edgecolor=color)
        ax.plot([med, med], [y - 0.21, y + 0.21], color=color, lw=2.4)
        ax.plot([p75, p90], [y, y], color=color, lw=1.2)
        text = f"trung vị {med:.0f} phút" if y else f"trung vị {vn(med / 60)} giờ"
        ax.text(p90 * 1.15, y, text, va="center", fontsize=10, color=INK)
    ax.set_xscale("log")
    ticks = [15, 30, 60, 120, 360, 720, 1440, 2880, 5760]
    ax.set_xticks(ticks)
    ax.set_xticklabels(["15'", "30'", "1 giờ", "2 giờ", "6 giờ", "12 giờ", "1 ngày", "2 ngày", "4 ngày"],
                       fontsize=9)
    ax.minorticks_off()
    ax.set_xlim(12, 16000)
    ax.set_yticks([1, 0])
    ax.set_yticklabels([r[0] for r in rows], fontsize=10)
    ax.set_ylim(-0.6, 1.6)
    ax.set_xlabel("Độ trễ từ đầu giờ / đầu ngày có bất thường tới lúc server ghi cảnh báo (thang log)")
    clean_axes(ax, "x")
    save(fig, "rq4_do_tre.png")


def draw_emulator_timeline() -> None:
    fig, ax = plt.subplots(figsize=(9.5, 2.6))
    ax.axhline(0, color=EDGE, lw=1)
    ax.add_patch(FancyBboxPatch((5.1, -0.18), 15.3, 0.36, boxstyle="round,pad=0,rounding_size=0.1",
                                fc=TIER1, ec=BLUE, lw=1))
    ax.text(12.75, 0.28, "trẻ dùng Chrome 00:05:06 – 00:20:26", ha="center", fontsize=9.5, color=INK)
    events = [(1.27, "worker chạy\n00:01"), (15.1, "đủ ngưỡng 10 phút\n(≈ 00:15)"),
              (31.9, "worker chạy, gửi cảnh báo;\nFCM tới máy phụ huynh\n00:31:54")]
    for x, label in events:
        ax.plot([x, x], [0, -0.35], color=INK, lw=1)
        ax.text(x, -0.45, label, ha="center", va="top", fontsize=9, color=INK)
    ax.annotate("", xy=(31.9, 0.85), xytext=(5.1, 0.85),
                arrowprops=dict(arrowstyle="<->", color=ORANGE, lw=1.4))
    ax.text(18.5, 0.95, "độ trễ 26,8 phút ≈ 10 phút để đủ ngưỡng + ≈ 17 phút chờ lần chạy kế của worker",
            ha="center", fontsize=9.5, color=INK)
    ax.set_xlim(-1, 36)
    ax.set_ylim(-1.35, 1.25)
    ax.set_xticks([0, 5, 10, 15, 20, 25, 30, 35])
    ax.set_xticklabels([f"00:{m:02d}" for m in (0, 5, 10, 15, 20, 25, 30, 35)], fontsize=9)
    ax.set_yticks([])
    for spine in ("top", "right", "left"):
        ax.spines[spine].set_visible(False)
    save(fig, "rq4_emulator.png")


COST = [  # (endpoint, request / 59 phút, thuộc đồ án?) — docs/thesis/11 mục 3
    ("heartbeat (60 giây/lần)", 59, False), ("blocked-videos (2 phút)", 32, False),
    ("blocked-apps (5 phút)", 14, False), ("policy (5 phút)", 12, False),
    ("app-usage theo ngày (5 phút)", 12, False), ("app-usage/hourly (30 phút)", 2, True),
    ("behavior-baseline (6 giờ)", 0, True), ("behavior-alerts (khi có cảnh báo)", 0, True),
]


def draw_cost() -> None:
    fig, ax = plt.subplots(figsize=(8, 3.4))
    ys = list(range(len(COST)))[::-1]
    for y, (_, n, ours) in zip(ys, COST):
        ax.barh(y, max(n, 0.4), color=ORANGE if ours else GRAY, height=0.62)
        ax.text(max(n, 0.4) + 1, y, str(n), va="center", fontsize=9)
    ax.set_yticks(ys)
    ax.set_yticklabels([c[0] for c in COST], fontsize=9.5)
    ax.set_xlabel("Số request của máy trẻ trong 59 phút (emulator, 14/12/2026)")
    ax.set_xlim(0, 68)
    handles = [plt.Rectangle((0, 0), 1, 1, color=GRAY), plt.Rectangle((0, 0), 1, 1, color=ORANGE)]
    ax.legend(handles, ["Có sẵn trong KidFun", "Do đồ án thêm"], frameon=False, fontsize=9.5,
              loc="lower right")
    clean_axes(ax, "x")
    save(fig, "rq4_chi_phi.png")


# ---------- chương 6: dữ liệu thật ----------

def draw_real_weekly() -> None:
    weeks = ["09/11", "16/11", "23/11", "30/11"]
    days = [6, 5, 2, 1]
    per_day = [1.3, 3.6, 2.5, 2.0]
    fig, axes = plt.subplots(1, 2, figsize=(9, 3))
    axes[0].bar(weeks, days, color=GRAY, width=0.55)
    axes[0].set_title("Số ngày máy trẻ có dữ liệu", fontsize=10.5)
    axes[1].bar(weeks, per_day, color=BLUE, width=0.55)
    axes[1].set_title("Cảnh báo tăng đột biến / ngày có dữ liệu", fontsize=10.5)
    for ax, vals in zip(axes, (days, per_day)):
        for i, v in enumerate(vals):
            ax.text(i, v + max(vals) * 0.03, f"{v:g}".replace(".", ","), ha="center", fontsize=9)
        ax.set_ylim(0, max(vals) * 1.25)
        ax.set_xlabel("Tuần bắt đầu từ")
        clean_axes(ax)
    fig.tight_layout()
    save(fig, "t83_theo_tuan.png")


# ---------- chương 7: tiến độ ----------

PLAN = [  # (việc, tuần kế hoạch bắt đầu, độ dài kế hoạch, tuần thực tế bắt đầu, độ dài thực tế)
    ("Thiết kế, EDA, bộ thu thập theo giờ", 1, 1, 1, 1),
    ("Bộ mô phỏng, đặc trưng", 2, 1, 2, 0.3),
    ("M1: cơ sở, XGBoost, Prophet, LSTM, xác suất", 3, 2, 2.2, 0.4),
    ("M2 tầng 2 + câu giải thích", 5, 1, 2.4, 0.4),
    ("M2 tầng 1, phản hồi, M3/M4", 6, 1, 2.6, 0.4),
    ("Tích hợp đầu cuối, AI Insights (T7)", 7, 1, 3, 2.45),
    ("Kiểm thử máy thật, hồi quy toàn bộ (T8)", 8, 1, 5.4, 4.6),
    ("Đo RQ4, đánh giá dữ liệu thật (T8)", 8, 1, 10, 0.45),
    ("Báo cáo giữa kì, báo cáo cuối, demo (T9)", 9, 1, 6, 4.6),
]


def draw_timeline() -> None:
    fig, ax = plt.subplots(figsize=(8.8, 4.6))
    for i, (_, ps, pl, rs, rl) in enumerate(PLAN):
        y = len(PLAN) - 1 - i
        ax.barh(y + 0.18, pl, left=ps, height=0.32, color="#cbd2d9", edgecolor=EDGE, lw=0.6)
        ax.barh(y - 0.18, rl, left=rs, height=0.32, color=BLUE, edgecolor="#1c5bb5", lw=0.6)
    ax.axvline(10, color="#d64545", lw=1.2, ls="--")
    ax.text(10.05, len(PLAN) - 0.4, "hết 9 tuần\n(13/12)", color="#d64545", fontsize=9, va="top")
    ax.set_yticks(range(len(PLAN)))
    ax.set_yticklabels([p[0] for p in reversed(PLAN)], fontsize=10)
    ax.set_xticks([i + 0.5 for i in range(1, 11)])
    ax.set_xticklabels([f"T{i}" for i in range(1, 10)] + ["+"])
    ax.set_xlim(1, 10.9)
    ax.set_xlabel("Tuần (12/10/2026 – 13/12/2026; \"+\" là 14–15/12)")
    clean_axes(ax, "x")
    handles = [plt.Rectangle((0, 0), 1, 1, color="#cbd2d9"), plt.Rectangle((0, 0), 1, 1, color=BLUE)]
    ax.legend(handles, ["Kế hoạch gốc", "Thực tế"], loc="lower left", fontsize=9.5, frameon=False,
              bbox_to_anchor=(0, -0.3), ncol=2)
    save(fig, "tien_do_cuoi.png")


def main() -> None:
    OUT.mkdir(exist_ok=True)
    use_times()
    for draw in (draw_collector, draw_m1_mae, draw_reliability, draw_m2_prauc, draw_latency,
                 draw_emulator_timeline, draw_cost, draw_real_weekly, draw_timeline):
        draw()
    print("Đã vẽ", ", ".join(sorted(p.name for p in OUT.glob("*.png"))))


if __name__ == "__main__":
    main()
