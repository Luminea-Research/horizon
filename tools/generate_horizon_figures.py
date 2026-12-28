"""Generates localized vector architecture diagrams (EN, DE, ZH) for Project Horizon."""
from __future__ import annotations

from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
FIG_DIR = ROOT / "publication" / "figures"

LOCALE = {
    "en": {
        "title": "Five-Layer Conceptual Framework Driven by Friction and Internal Drive",
        "subtitle": "From Physical Form and Latent World Models (JEPA) to Finite Life Cycles, Changing Worlds, and Culture",
        "left_hdr": "2026 Luminea Cycle",
        "left_sub": "(Empirical Scope)",
        "right_hdr": "PERVASIVE RULE",
        "right_title": "FRICTION &amp; DRIVE",
        "right_items": [
            "Non-equilibrium &amp;",
            "energy deficits",
            "Finite life cycle:",
            "birth, renewal &amp; death",
            "Wear, scarcity &amp;",
            "catastrophes",
            "Parasites, rivalry",
            "&amp; social conflict",
            "Prediction error &amp;",
            "open epistemic curiosity",
        ],
        "right_foot": "Friction + drive sustain",
        "right_foot2": "change across all layers",
        "layers": [
            (
                "LAYER 5",
                "Mutual World-Modeling, Society &amp; Culture",
                "Synergies of imperfect agents; communication, norms vs. drives, social institutions &amp; shared memory.",
                "Agora (null in 2D)",
                "#1e3a5f",
                "#eff6ff",
                "#93c5fd",
            ),
            (
                "LAYER 4",
                "Exogenous Environmental Change &amp; Niche Construction",
                "Independent environmental cycles (climate, seasons) coupled with agent-driven habitat modification.",
                "Exogenous only (Agora)",
                "#155e75",
                "#ecfeff",
                "#67e8f9",
            ),
            (
                "LAYER 3",
                "Life Cycles, Developmental Blueprints &amp; Genetic Variation",
                "Birth–learning–reproduction–teaching–death; mutation, variation &amp; meiosis create degrees of freedom.",
                "Chiasma &amp; Karyon",
                "#0f766e",
                "#f0fdfa",
                "#5eead4",
            ),
            (
                "LAYER 2",
                "Latent World Models &amp; Cross-Context Learning (JEPA)",
                "Predicts latent states zₜ₊₁ = f(zₜ, aₜ) across world &amp; internal state; transfer &amp; social transmission.",
                "Sensorium &amp; Agora (2D)",
                "#047857",
                "#ecfdf5",
                "#6ee7b7",
            ),
            (
                "LAYER 1",
                "Physical Form, Energy Budget &amp; Structural Wear",
                "Substrate-general self-maintenance: finite energy, material wear, repair &amp; intrinsic persistence stakes.",
                "Idealized in 2D",
                "#334155",
                "#f8fafc",
                "#cbd5e1",
            ),
        ],
        "bottom_note": "Pragmatic Epistemic Arbiter: Physical reality — causal prediction, persistence, and discovery beyond human-centric benchmarks.",
    },
    "de": {
        "title": "Fünf-Schichten-Arbeitsmodell im Zusammenspiel von Reibung und Antrieb",
        "subtitle": "Von Gestalt und latenten Weltmodellen (JEPA) zu Lebenszyklen, sich wandelnden Umwelten und Kultur",
        "left_hdr": "Luminea-Zyklus 2026",
        "left_sub": "(Empirischer Bereich)",
        "right_hdr": "DURCHDRINGENDE REGEL",
        "right_title": "REIBUNG &amp; ANTRIEB",
        "right_items": [
            "Nichtgleichgewicht &amp;",
            "Mangelzustände",
            "Endlicher Lebenszyklus:",
            "Geburt, Erneuerung, Tod",
            "Verschleiß, Knappheit",
            "&amp; Katastrophen",
            "Parasiten, Rivalität",
            "&amp; sozialer Konflikt",
            "Vorhersagefehler &amp;",
            "offener Wissensdurst",
        ],
        "right_foot": "Reibung + Antrieb halten",
        "right_foot2": "alle 5 Schichten in Bewegung",
        "layers": [
            (
                "SCHICHT 5",
                "Gegenseitige Weltmodellierung, Gesellschaft &amp; Kultur",
                "Austausch &amp; Synergien Unvollkommener; Kommunikation, Triebe vs. Regeln, Kultur &amp; externe Speicher.",
                "Agora (Null in 2D)",
                "#1e3a5f",
                "#eff6ff",
                "#93c5fd",
            ),
            (
                "SCHICHT 4",
                "Exogener Umweltwandel &amp; offene Nischenkonstruktion",
                "Eigenständige Umweltdynamik (Tag/Nacht, Klima, Tektonik) im Verbund mit aktiver Nischenveränderung.",
                "Nur exogen (Agora)",
                "#155e75",
                "#ecfeff",
                "#67e8f9",
            ),
            (
                "SCHICHT 3",
                "Lebenszyklus, Entwicklungsbauplan &amp; genetische Variation",
                "Geburt–Lernen–Weitergabe–Tod; Mutation, Variation &amp; Rekombination eröffnen Freiheitsgrade.",
                "Chiasma &amp; Karyon",
                "#0f766e",
                "#f0fdfa",
                "#5eead4",
            ),
            (
                "SCHICHT 2",
                "Latentes Weltmodell &amp; Transferlernen (JEPA-Prinzip)",
                "Vorhersage zₜ₊₁ = f(zₜ, aₜ) für Außenwelt &amp; Eigenzustand; kontextfremder Transfer &amp; Weitergabe.",
                "Sensorium &amp; Agora (2D)",
                "#047857",
                "#ecfdf5",
                "#6ee7b7",
            ),
            (
                "SCHICHT 1",
                "Gestalt, Energiehaushalt &amp; Verschleiß",
                "Substratneutrale Selbsterhaltung: endliche Energie, Abnutzung, Wartung &amp; eigene Existenzrelevanz.",
                "Idealisiert in 2D",
                "#334155",
                "#f8fafc",
                "#cbd5e1",
            ),
        ],
        "bottom_note": "Pragmatische epistemische Prüfinstanz: Physikalische Realität — kausale Vorhersage, Bestehen &amp; Entdeckung jenseits anthropozentrischer Benchmarks.",
    },
    "zh": {
        "title": "摩擦与内在驱动力共同作用的五层概念框架",
        "subtitle": "从物理形态与潜空间世界模型（JEPA）走向有限生命周期、动态环境与社会文化",
        "left_hdr": "2026 Luminea 周期",
        "left_sub": "（实证覆盖范围）",
        "right_hdr": "贯穿性原则",
        "right_title": "摩擦与驱动力",
        "right_items": [
            "非平衡态与",
            "匮乏状态",
            "有限生命周期：",
            "诞生、更新与消亡",
            "损耗、稀缺",
            "与环境灾变",
            "寄生、竞争",
            "与社会冲突",
            "预测误差与",
            "开放式求知欲",
        ],
        "right_foot": "摩擦与驱动力共同",
        "right_foot2": "维持全部五层演化",
        "layers": [
            (
                "第 5 层",
                "交互世界建模、社会结构与文化",
                "不完美个体间的交流与协同；规则与冲动的张力、社会制度与文字等外部记忆。",
                "Agora（二维零效应）",
                "#1e3a5f",
                "#eff6ff",
                "#93c5fd",
            ),
            (
                "第 4 层",
                "外生环境变化与开放式生态位构建",
                "独立环境节律（昼夜、季节、气候、地质）与主体主动改造环境相互作用。",
                "仅含外生变化（Agora）",
                "#155e75",
                "#ecfeff",
                "#67e8f9",
            ),
            (
                "第 3 层",
                "生命周期、发育蓝图与遗传变异",
                "诞生—学习—繁衍—传授—消亡；突变、变异与重组创造学习自由度而非僵化限制。",
                "Chiasma 与 Karyon",
                "#0f766e",
                "#f0fdfa",
                "#5eead4",
            ),
            (
                "第 2 层",
                "潜空间世界模型与跨情境迁移学习（JEPA）",
                "联合预测外部世界与自身状态 zₜ₊₁ = f(zₜ, aₜ)；支持跨领域迁移与代际传授。",
                "Sensorium 与 Agora",
                "#047857",
                "#ecfdf5",
                "#6ee7b7",
            ),
            (
                "第 1 层",
                "物理形态、能量收支与结构损耗",
                "跨基底自我维持：有限能量、材料磨损、主动维护及由此产生的内在存续利害。",
                "二维理想化建模",
                "#334155",
                "#f8fafc",
                "#cbd5e1",
            ),
        ],
        "bottom_note": "务实的认识论检验标准：物理现实——超越人类中心基准的因果预测、存续能力与未知发现。",
    },
}


def build_svg(lang: str) -> str:
    d = LOCALE[lang]
    font_family = (
        '"Microsoft YaHei", "PingFang SC", "Noto Sans SC", "Segoe UI", Arial, sans-serif'
        if lang == "zh"
        else '"Segoe UI", Helvetica, Arial, sans-serif'
    )

    width = 960
    height = 565

    parts = [
        f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {width} {height}" width="{width}" height="{height}">',
        "  <defs>",
        '    <linearGradient id="bgGrad" x1="0" y1="0" x2="0" y2="1">',
        '      <stop offset="0%" stop-color="#ffffff"/>',
        '      <stop offset="100%" stop-color="#f8fafc"/>',
        "    </linearGradient>",
        '    <linearGradient id="frictionGrad" x1="0" y1="0" x2="0" y2="1">',
        '      <stop offset="0%" stop-color="#7c2d12"/>',
        '      <stop offset="50%" stop-color="#9a3412"/>',
        '      <stop offset="100%" stop-color="#b45309"/>',
        "    </linearGradient>",
        "  </defs>",
        f'  <rect x="1" y="1" width="{width - 2}" height="{height - 2}" rx="12" fill="url(#bgGrad)" stroke="#cbd5e1" stroke-width="1.5"/>',
        f'  <text x="{width // 2}" y="34" text-anchor="middle" font-family={font_family!r} font-size="16.5" font-weight="700" fill="#0f172a">{d["title"]}</text>',
        f'  <text x="{width // 2}" y="55" text-anchor="middle" font-family={font_family!r} font-size="11.8" fill="#475569">{d["subtitle"]}</text>',
        '  <line x1="32" y1="68" x2="928" y2="68" stroke="#e2e8f0" stroke-width="1.2"/>',
    ]

    parts.append(
        f'  <text x="92" y="88" text-anchor="middle" font-family={font_family!r} font-size="11" font-weight="700" fill="#475569">{d["left_hdr"]}</text>'
    )
    parts.append(
        f'  <text x="92" y="102" text-anchor="middle" font-family={font_family!r} font-size="10" fill="#64748b">{d["left_sub"]}</text>'
    )

    start_y = 114
    card_h = 68
    gap_y = 12
    card_x = 166
    card_w = 572

    for idx, (tag, ltitle, ldesc, scope, accent, bg, border) in enumerate(d["layers"]):
        y = start_y + idx * (card_h + gap_y)
        cy = y + card_h // 2

        parts.append(
            f'  <rect x="24" y="{y + 18}" width="130" height="32" rx="6" fill="#f1f5f9" stroke="#cbd5e1" stroke-width="1"/>'
        )
        parts.append(
            f'  <text x="89" y="{y + 38}" text-anchor="middle" font-family={font_family!r} font-size="10.5" font-weight="600" fill="#334155">{scope}</text>'
        )
        parts.append(
            f'  <line x1="154" y1="{cy}" x2="{card_x}" y2="{cy}" stroke="#94a3b8" stroke-width="1.2" stroke-dasharray="3,2"/>'
        )

        parts.append(
            f'  <rect x="{card_x}" y="{y}" width="{card_w}" height="{card_h}" rx="8" fill="{bg}" stroke="{border}" stroke-width="1.4"/>'
        )
        parts.append(
            f'  <rect x="{card_x}" y="{y}" width="8" height="{card_h}" rx="3" fill="{accent}"/>'
        )
        parts.append(
            f'  <rect x="{card_x + 18}" y="{y + 11}" width="72" height="20" rx="4" fill="{accent}"/>'
        )
        parts.append(
            f'  <text x="{card_x + 54}" y="{y + 25}" text-anchor="middle" font-family={font_family!r} font-size="10" font-weight="700" fill="#ffffff">{tag}</text>'
        )
        parts.append(
            f'  <text x="{card_x + 100}" y="{y + 26}" font-family={font_family!r} font-size="13.2" font-weight="700" fill="#0f172a">{ltitle}</text>'
        )
        parts.append(
            f'  <text x="{card_x + 18}" y="{y + 50}" font-family={font_family!r} font-size="11.0" fill="#334155">{ldesc}</text>'
        )

        if idx > 0:
            ay_bot = y - 1
            ay_top = y - gap_y + 2
            ax = card_x + card_w // 2
            parts.append(
                f'  <line x1="{ax}" y1="{ay_bot}" x2="{ax}" y2="{ay_top + 3}" stroke="#64748b" stroke-width="1.5"/>'
            )
            parts.append(
                f'  <polygon points="{ax},{ay_top - 1} {ax - 4.5},{ay_top + 5} {ax + 4.5},{ay_top + 5}" fill="#64748b"/>'
            )

        fx_start = 762
        fx_end = card_x + card_w + 2
        parts.append(
            f'  <line x1="{fx_start}" y1="{cy}" x2="{fx_end + 5}" y2="{cy}" stroke="#b45309" stroke-width="1.6"/>'
        )
        parts.append(
            f'  <polygon points="{fx_end},{cy} {fx_end + 6},{cy - 4} {fx_end + 6},{cy + 4}" fill="#b45309"/>'
        )

    total_h = 5 * card_h + 4 * gap_y
    parts.append(
        f'  <rect x="762" y="{start_y}" width="174" height="{total_h}" rx="10" fill="url(#frictionGrad)"/>'
    )
    parts.append(
        f'  <text x="849" y="{start_y + 26}" text-anchor="middle" font-family={font_family!r} font-size="9.5" font-weight="700" letter-spacing="0.8" fill="#fed7aa">{d["right_hdr"]}</text>'
    )
    parts.append(
        f'  <text x="849" y="{start_y + 51}" text-anchor="middle" font-family={font_family!r} font-size="15.2" font-weight="800" fill="#ffffff">{d["right_title"]}</text>'
    )
    parts.append(
        f'  <line x1="784" y1="{start_y + 66}" x2="914" y2="{start_y + 66}" stroke="rgba(255,255,255,0.32)" stroke-width="1"/>'
    )

    iy = start_y + 92
    for i, item in enumerate(d["right_items"]):
        if i % 2 == 0 and i > 0:
            iy += 10
        weight = "600" if i % 2 == 0 else "400"
        fill = "#fff7ed" if i % 2 == 0 else "#ffedd5"
        parts.append(
            f'  <text x="849" y="{iy}" text-anchor="middle" font-family={font_family!r} font-size="11.2" font-weight="{weight}" fill="{fill}">{item}</text>'
        )
        iy += 18

    parts.append(
        f'  <line x1="784" y1="{start_y + total_h - 46}" x2="914" y2="{start_y + total_h - 46}" stroke="rgba(255,255,255,0.32)" stroke-width="1"/>'
    )
    parts.append(
        f'  <text x="849" y="{start_y + total_h - 26}" text-anchor="middle" font-family={font_family!r} font-size="10.2" font-weight="600" fill="#fde68a">{d["right_foot"]}</text>'
    )
    parts.append(
        f'  <text x="849" y="{start_y + total_h - 11}" text-anchor="middle" font-family={font_family!r} font-size="10.2" font-weight="600" fill="#fde68a">{d["right_foot2"]}</text>'
    )

    bot_y = start_y + total_h + 18
    parts.append(
        f'  <rect x="24" y="{bot_y}" width="912" height="32" rx="6" fill="#0f172a"/>'
    )
    parts.append(
        f'  <text x="{width // 2}" y="{bot_y + 20}" text-anchor="middle" font-family={font_family!r} font-size="11.2" font-weight="600" fill="#f8fafc">{d["bottom_note"]}</text>'
    )

    parts.append("</svg>\n")
    return "\n".join(parts)


def main() -> None:
    FIG_DIR.mkdir(parents=True, exist_ok=True)
    for lang in ("en", "de", "zh"):
        out = FIG_DIR / f"fig1_five_layer_architecture_{lang}.svg"
        out.write_text(build_svg(lang), encoding="utf-8")
        print(f"[PASS] Wrote {out} ({out.stat().st_size} bytes)")


if __name__ == "__main__":
    main()
