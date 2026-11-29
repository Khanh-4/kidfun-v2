"""Vẽ hình cho báo cáo giữa kì: kiến trúc hai tầng và tiến độ so với kế hoạch.

Chạy:  python3 hinh_giua_ki.py   → hinh_giua_ki/kien_truc.png, hinh_giua_ki/tien_do.png
"""
from pathlib import Path

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib import font_manager
from matplotlib.patches import FancyArrowPatch, FancyBboxPatch

HERE = Path(__file__).resolve().parent
OUT = HERE / "hinh_giua_ki"
WIN_FONTS = Path("/mnt/c/Windows/Fonts")

INK = "#1f2933"
MUTED = "#52606d"
TIER1 = "#e3f2fd"
TIER2 = "#fff4e5"
NEUTRAL = "#f1f3f5"
EDGE = "#7b8794"
DPI = 200


def use_times() -> None:
    for name in ("times.ttf", "timesbd.ttf", "timesi.ttf"):
        path = WIN_FONTS / name
        if path.exists():
            font_manager.fontManager.addfont(str(path))
    plt.rcParams["font.family"] = "Times New Roman"
    plt.rcParams["font.size"] = 11


def box(ax, x, y, w, h, title, lines, fill):
    ax.add_patch(FancyBboxPatch((x, y), w, h, boxstyle="round,pad=0.02,rounding_size=0.08",
                                fc=fill, ec=EDGE, lw=1))
    ax.text(x + w / 2, y + h - 0.22, title, ha="center", va="top", fontsize=11.5,
            fontweight="bold", color=INK)
    for i, line in enumerate(lines):
        ax.text(x + w / 2, y + h - 0.62 - i * 0.34, line, ha="center", va="top",
                fontsize=10, color=MUTED)


def arrow(ax, start, end, label="", offset=(0, 0.14), rad=0.0):
    ax.add_patch(FancyArrowPatch(start, end, arrowstyle="-|>", mutation_scale=12, lw=1.1,
                                 color=INK, connectionstyle=f"arc3,rad={rad}"))
    if label:
        mx, my = (start[0] + end[0]) / 2 + offset[0], (start[1] + end[1]) / 2 + offset[1]
        ax.text(mx, my, label, ha="center", va="bottom", fontsize=9.5, color=INK,
                bbox=dict(fc="white", ec="none", pad=1))


def draw_architecture() -> None:
    fig, ax = plt.subplots(figsize=(10, 5.6))
    ax.set_xlim(0, 12)
    ax.set_ylim(0, 7)
    ax.axis("off")

    box(ax, 0.2, 3.9, 3.2, 2.8, "Máy trẻ (Android, Kotlin)",
        ["Bộ thu thập theo giờ", "WorkManager 30 phút/lần",
         "Tầng 1: luật khuya, đột biến", "so với mức thường ngày"], TIER1)
    box(ax, 4.4, 3.9, 3.2, 2.8, "Backend (Node.js, Vercel)",
        ["API /api/child/*, /api/cron/*", "PostgreSQL (Supabase)",
         "AppUsageHourly, BehaviorAlert,", "UsagePrediction, HabitInsight"], NEUTRAL)
    box(ax, 8.6, 3.9, 3.2, 2.8, "App phụ huynh (Flutter)",
        ["Thông báo FCM kèm câu", "giải thích, nút Đúng/Được phép",
         "Tab AI Insights: dự đoán,", "heatmap, thói quen, gợi ý"], NEUTRAL)
    box(ax, 4.4, 0.3, 3.2, 2.6, "Tác vụ ban đêm (Python)",
        ["GitHub Actions, 21:05 giờ VN", "Mức thường ngày cho tầng 1",
         "M1 dự đoán, M2 tầng 2 (DBSCAN)", "M3 nhóm thói quen, M4 gợi ý"], TIER2)

    arrow(ax, (3.4, 5.9), (4.4, 5.9), "dữ liệu theo giờ")
    arrow(ax, (3.4, 4.9), (4.4, 4.9), "cảnh báo tầng 1")
    arrow(ax, (7.6, 5.3), (8.6, 5.3), "FCM")
    arrow(ax, (8.6, 4.4), (7.6, 4.4), "phản hồi", offset=(0, -0.42))
    arrow(ax, (5.4, 3.9), (5.4, 2.9), "đọc dữ liệu", offset=(-0.75, -0.05))
    arrow(ax, (6.6, 2.9), (6.6, 3.9), "ghi kết quả", offset=(0.75, -0.05))
    arrow(ax, (4.4, 4.15), (1.8, 3.9), "mức thường ngày", offset=(-0.2, -0.55), rad=-0.25)

    ax.text(0.2, 0.55, "Tầng 1: chạy ngay trên máy trẻ,\nbáo trong vòng ~30 phút",
            fontsize=10, color=INK, bbox=dict(fc=TIER1, ec=EDGE, pad=4))
    ax.text(8.6, 0.55, "Tầng 2: chạy theo lô mỗi đêm,\nkhông cần máy chủ AI thường trực",
            fontsize=10, color=INK, bbox=dict(fc=TIER2, ec=EDGE, pad=4))
    fig.savefig(OUT / "kien_truc.png", dpi=DPI, bbox_inches="tight")
    plt.close(fig)


PLAN = [  # (việc, tuần kế hoạch bắt đầu, độ dài kế hoạch, tuần thực tế bắt đầu, độ dài thực tế)
    ("Thiết kế, EDA, bộ thu thập theo giờ", 1, 1, 1, 1),
    ("Bộ mô phỏng, đặc trưng", 2, 1, 2, 0.3),
    ("M1: cơ sở, XGBoost, Prophet, LSTM, xác suất", 3, 2, 2.2, 0.4),
    ("M2 tầng 2 + câu giải thích", 5, 1, 2.4, 0.4),
    ("M2 tầng 1, phản hồi, M3/M4", 6, 1, 2.6, 0.4),
    ("Tích hợp đầu cuối, AI Insights (T7)", 7, 1, 3, 2.45),
    ("Kiểm thử máy thật, đánh giá cuối (T8)", 8, 1, 5.4, 4.6),
    ("Báo cáo, slide, demo (T9)", 9, 1, 6, 4),
]
TODAY_WEEK = 8 + 4 / 7  # thứ Sáu 04/12/2026 trong tuần 8


def draw_timeline() -> None:
    fig, ax = plt.subplots(figsize=(8.5, 4.4))
    for i, (name, ps, pl, rs, rl) in enumerate(PLAN):
        y = len(PLAN) - 1 - i
        ax.barh(y + 0.18, pl, left=ps, height=0.32, color="#cbd2d9", edgecolor=EDGE, lw=0.6)
        ax.barh(y - 0.18, rl, left=rs, height=0.32, color="#2f80ed", edgecolor="#1c5bb5", lw=0.6)
    ax.axvline(TODAY_WEEK, color="#d64545", lw=1.4, ls="--")
    ax.text(TODAY_WEEK + 0.05, len(PLAN) - 0.45, "giữa kì\n(04/12)", color="#d64545", fontsize=9.5,
            va="top")
    ax.set_yticks(range(len(PLAN)))
    ax.set_yticklabels([p[0] for p in reversed(PLAN)], fontsize=10)
    ax.set_xticks([i + 0.5 for i in range(1, 10)])
    ax.set_xticklabels([f"T{i}" for i in range(1, 10)])
    ax.set_xlim(1, 10)
    ax.set_xlabel("Tuần (12/10/2026 – 13/12/2026)")
    for spine in ("top", "right"):
        ax.spines[spine].set_visible(False)
    ax.grid(axis="x", color="#e4e7eb", lw=0.6)
    ax.set_axisbelow(True)
    handles = [plt.Rectangle((0, 0), 1, 1, color="#cbd2d9"), plt.Rectangle((0, 0), 1, 1, color="#2f80ed")]
    ax.legend(handles, ["Kế hoạch gốc", "Thực tế (T8, T9 tới 13/12 là dự kiến)"], loc="lower left",
              fontsize=9.5, frameon=False, bbox_to_anchor=(0, -0.32), ncol=2)
    fig.savefig(OUT / "tien_do.png", dpi=DPI, bbox_inches="tight")
    plt.close(fig)


def main() -> None:
    OUT.mkdir(exist_ok=True)
    use_times()
    draw_architecture()
    draw_timeline()
    print("Đã vẽ kien_truc.png, tien_do.png")


if __name__ == "__main__":
    main()
